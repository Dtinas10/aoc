using Test
using BenchmarkTools

function parsing(lines)
    return split(lines,"")
end

function prob1(lines)
    v = repeat("roygbv",1000)
    d = lines[1] == 'r' ? 6 : 0
    for (idx1, l1) in enumerate(lines)
        for idx2 in (d+1):(d+7)
            if l1 == v[idx2]
                d+=(idx2-d)
                break
            end
        end
    end
    return d-1
end
prob1("roygbv")

function prob2(lines) # solution 67156852 
    lines = parsing(lines)
    
    r = count(x -> x == "r", lines) 
    o = count(x -> x == "o", lines) 
    y = count(x -> x == "y", lines)  
    g = count(x -> x == "g", lines)  
    b = count(x -> x == "b", lines)  
    v = count(x -> x == "v", lines) 
    t = count(x -> x == 0, [r,o,y,g,b,v]) > 0 ? 6 : 5
    return 6*r + 6*o + 6*y + 6*g + 6*b + 6*v - (t-count(x -> x == 0, [r,o,y,g,b,v])) 
end

@testset "test data" begin     
    @test prob1("obbvb") == 16
    @test prob1("roygbv") == 11
    @test prob1("vbgyor") == 30 
    @test prob1("vvvvvv") == 35
    @test prob2("rybryb") == 33
    @test prob2("groovyyoyo") == 55
    @test prob2("roygbvroygbvroygbv") == 103
end


lines = readlines("data/2.txt")[1]
println()
println("Solution 1: ", prob1(lines) )
print("btime 1: ")
@btime prob1($lines) 

println()
println("Solution 2: ", prob2(lines))
print("btime 2: ")
@btime prob2($lines)