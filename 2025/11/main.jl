using BenchmarkTools

struct Devices
    name  :: String
    outs :: Vector{String}
end

function parse_line(line::AbstractString)
    m_req = match(r"([\D,]+)\:", line)
    name = String(m_req.captures[1])
    s_outs = match(r"\:([\D,]+)", line)
    s_outs = strip(s_outs.captures[1])
    outs = Vector{String}(split(s_outs," "))
    return Devices(name, outs)
end


function read_devices(file_name::String)
    devices = Devices[]
    open(file_name) do f
        for line in eachline(f)
            s = strip(line)
            push!(devices, parse_line(s))
        end
    end
    return devices
end


function find_pathssssss(devices,start,final)
    paths = []
    total = 0
    for d in devices 
        if d.name == start
            paths = vcat(paths,d.outs)
            break
        end
    end
    while !isempty(paths)
        current = pop!(paths)
        if current == final
            total += 1
        else
            for d in devices 
                if d.name == current
                    paths = vcat(paths,d.outs)
                    break
                end
            end
        end
    end
    return total
end

function find_paths(devices, start, final)
    # build dict
    g = Dict{String,Vector{String}}()
    for d in devices
        g[d.name] = d.outs
    end

    paths = String[]   # stack de nós a visitar
    total = 0

    append!(paths, get(g, start, String[]))

    while !isempty(paths)
        current = pop!(paths)
        if current == final
            total += 1
        else
            outs = get(g, current, String[])
            append!(paths, outs)
        end
    end

    return total
end




function main(file_name)
    devices = read_devices(file_name)
    total = find_paths(devices,"you","out")
    return total
end

#PART 2



# function finds_sf(devices,start,final)
#     paths = Vector{Vector{String}}()
#     total = 0
#     for d in devices 
#         if d.name == start
#             for o in d.outs
#                 paths = push!(paths,[o])
#             end
#             break
#         end
#     end
#     while !isempty(paths)
#         current = pop!(paths)
#         if current[end] == final
#             total += 1
#         else
#             for d in devices 
#                 if d.name == current[end]
#                     for o in d.outs
#                         paths = push!(paths,vcat(current,o))
#                     end
#                     break
#                 end
#             end
#         end
#     end
#     return total
# end

# function find_paths2(devices)


#     return finds_sf(devices,"svr","fft")*finds_sf(devices,"fft","dac")*finds_sf(devices,"dac","out")
#     # paths = Vector{Vector{String}}()
#     # total = 0
#     # for d in devices 
#     #     if d.name == "svr"
#     #         for o in d.outs
#     #             paths = push!(paths,[o])
#     #         end
#     #         break
#     #     end
#     # end
#     # while !isempty(paths)
#     #     current = pop!(paths)
#     #     if current[end] == "out"
#     #         if "dac" in current && "fft" in current
#     #             total += 1
#     #         end
#     #     else
#     #         for d in devices 
#     #             if d.name == current[end]
#     #                 for o in d.outs
#     #                     paths = push!(paths,vcat(current,o))
#     #                 end
#     #                 break
#     #             end
#     #         end
#     #     end
#     # end
#     # return total
# end


function main2(file_name)
    devices = read_devices(file_name)
    println("Part 1")
    a = find_paths(devices,"svr","fft")
    println("Part 2")
    b = find_paths(devices,"fft","dac")
    println("Part 3")
    c = find_paths(devices,"dac","out")
    return a*b*c
end






# file_name = "11/test.txt"
file_name = "11/test2.txt"
file_name = "11/input.txt"
# @btime result1 = main(file_name)
result1 = main(file_name)
result1 = main2(file_name)
# println("Part 1:")
# @btime r1 = main(file_name)
# println("Part 2:")
@btime r2 = main2(file_name)

