using Test
using BenchmarkTools

function counting(lines)
    v = zeros(Int64,1000)
    for lines in lines
        y = parse(Int64, lines)
        v[y] = v[y]+1        
    end
    return v
end

function prob1(lines) # solution 289762200
    v = counting(lines)
    a = argmax(v)
    v[a] = -1
    b = argmax(v)
    v[b] = -1
    c = argmax(v)
    return a*b*c

end

function prob2(lines) # solution 67156852 
    v = counting(lines)
    v = [iszero(x) ?  4000 : x for x in v]
    a = argmin(v)
    v[a] = 4000
    b = argmin(v)
    v[b] = 4000
    c = argmin(v)
    return a*b*c
end


@testset "test data" begin
    @test prob1(readlines("data/1_test.txt")) == 186276
    @test prob2(readlines("data/1_test.txt")) == 193050
end

lines =readlines("data/1.txt")
println()
println("Solution 1: ", prob1(lines)) 
print("btime 1: ")
@btime prob1($lines) 

println()
println("Solution 2: ", prob2(lines))
print("btime 2: ")
@btime prob2($lines)