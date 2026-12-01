using Test
using BenchmarkTools
function build_hist(path="data/1.txt")
    f = open(path, "r")
    v = zeros(Int64,1000)
    for lines in readlines(f)
        y = parse(Int64, lines)
        v[y] = v[y]+1        
    end
    close(f)
    return v
end

function prob1(path="data/1.txt") # solution 289762200
    v = build_hist(path)
    a = argmax(v)
    v[a] = -1
    b = argmax(v)
    v[b] = -1
    c = argmax(v)
    return a*b*c

end

function prob2(path="data/1.txt") # solution 67156852 
    v = build_hist(path)
    v = [iszero(x) ?  4000 : x for x in v]
    a = argmin(v)
    v[a] = 4000
    b = argmin(v)
    v[b] = 4000
    c = argmin(v)
    return a*b*c
end

@testset "test data" begin
    @test prob1("data/1_test.txt") == 186276
    @test prob2("data/1_test.txt") == 193050
end

println()
println("Solution 1: ", prob1()) 
print("btime 1: ")
@btime prob1() 

println()
println("Solution 2: ", prob1())
print("btime 2: ")
@btime prob2()