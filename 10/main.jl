using BenchmarkTools

struct Machine{T<:Unsigned}
    target  :: T          
    buttons :: Vector{T}  
end


function parse_pattern(s)::UInt64
    # s tipo ".##."
    bits = zero(UInt64)
    for (i, c) in enumerate(s)
        if c == '#'
            bits |= 1 << (i-1)   # bit i-1 a 1
        end
    end
    return bits
end

function parse_button(idxs)::UInt64
    mask = zero(UInt64)
    for i in idxs
        mask |= UInt64(1) << i
    end
    return mask
end

function parse_line(line::AbstractString)::Machine{UInt64}
    # 1)  [ e ]
    m_pat = match(r"\[([.#]+)\]", line)
    pattern_str = m_pat.captures[1]
    target_bits = parse_pattern(pattern_str)

    # 2)  ( )
    btn_matches = collect(eachmatch(r"\(([\d,]+)\)", line))
    button_masks = UInt64[]
    for m in btn_matches
        content = m.captures[1]    # ex: "0,3,4"
        idxs = parse.(Int, split(content, ","))
        push!(button_masks, parse_button(idxs))
    end

    return Machine(target_bits, button_masks)
end

function read_machines(file_name::String)
    machines = Machine{UInt64}[]
    open(file_name) do f
        for line in eachline(f)
            s = strip(line)
            push!(machines, parse_line(s))
        end
    end
    return machines
end

function min_presses(machine::Machine{UInt64})
    target = machine.target
    buttons = machine.buttons
    m = length(buttons)

    best = typemax(Int)

    for mask in 0:(1<<m)-1
        state = UInt64(0)
        presses = 0
        for j in 1:m
            if (mask >> (j-1)) & 0x1 == 1
                state ⊻= buttons[j]
                presses += 1
                presses >= best && break
            end
        end
        if state == target && presses < best
            best = presses
        end
    end

    return best
end


function main(file_name)
    machines = read_machines(file_name)
    total = sum(min_presses(m) for m in machines)
    return total
end


### PART 2
using JuMP, HiGHS

struct Machine2
    target  :: Vector{Int}
    buttons :: Vector{Vector{Int}}
end


function parse_line2(line::AbstractString)
    # target example {3,5,4,7}
    m_req = match(r"\{([\d,]+)\}", line)

    target = parse.(Int, split(m_req.captures[1], ","))

    k = length(target)  

    btn_matches = collect(eachmatch(r"\(([\d,]+)\)", line))
    buttons = Vector{Vector{Int}}()

    for m in btn_matches
        idxs = parse.(Int, split(m.captures[1], ","))
        v = zeros(Int, k)
        for i in idxs
            v[i+1] += 1    
        end
        push!(buttons, v)
    end

    return Machine2(target, buttons)
end



function read_machines2(file_name::String)
    machines = Machine2[]
    open(file_name) do f
        for line in eachline(f)
            s = strip(line)
            push!(machines, parse_line2(s))
        end
    end
    return machines
end


function min_presses2(m::Machine2)
    target = m.target
    bott = m.buttons
    n = size(bott)[1]

    A = hcat(bott...)           

    model = Model(HiGHS.Optimizer)
    set_silent(model)
    @variable(model, x[1:n] >= 0, Int)
    @constraint(model, A * x .== target)
    @objective(model, Min, sum(x))

    optimize!(model)
    return objective_value(model)
end


function main2(file_name)
    machines = read_machines2(file_name)
    total = 0
    for (idx,m ) in enumerate(machines)
        # println("Machines ",idx)
        total += min_presses2(m)
    end
    return total
end






file_name = "10/test.txt"
file_name = "10/input.txt"
# result1 = main(file_name)
# result2 = main2(file_name)
# @btime machines = main(file_name)
println("Part 1:")
@btime r1 = main(file_name)
println("Part 2:")
@btime r2 = main2(file_name)

