using Test
using BenchmarkTools


function issquare(m,idx,idx2,d)
    if d+idx > size(m)[1] 
        return 0
    end
    if m[idx+d][idx2] == '#' && m[idx+d][idx2+d] == '#' 
        return 1 
    else
        return 0
    end
end

function issquare2(m,idx,idx2,dl,dc)
    if dl+idx > size(m)[1] || (idx2-dl) < 1  || idx2+dc> size(m)[1] || idx+dc > size(m)[1] || (idx+dc+dl) > size(m)[1]
        return 0
    end
    if m[idx+dc][idx2-dl] == '#' && m[(idx+dc)+dl][(idx2-dl)+dc] == '#' 
            return 1 
    else
        return 0
    end
end

function prob1(lines)
    t = 0
    m = map(collect,lines)
    for (idx,line) in enumerate(m)
        for (idx2,l) in enumerate(line)
            if l == '#'
                for (d,c) in enumerate(line[(idx2+1):end])
                    if c == '#'
                        t += @inbounds issquare(m, idx, idx2, d) 
                    end
                end
            end
        end
    end
    return t
end

function prob2(lines)
    t = 0
    m = map(collect,lines)
    @inbounds for (idx,line) in enumerate(m)
        for (idx2,l) in enumerate(line)
            if l == '#'
                for (dl,cl) in enumerate(m[idx+1:end])
                    for (dc,c) in enumerate(cl[(idx2+1):end])
                        if c == '#'
                            t +=  issquare2(m, idx, idx2, dl, dc) 
                        end
                    end
                end
            end
        end
    end
    return t + prob1(lines)
end

@testset "test data" begin     
    @test prob1(readlines("data/3_test_1-1.txt")) == 1
    @test prob1(readlines("data/3_test_1-2.txt")) == 1
    @test prob1(readlines("data/3_test_1-3.txt")) == 1 
    @test prob1(readlines("data/3_test_1-4.txt")) == 1
    @test prob1(readlines("data/3_test_2-1.txt")) == 2
    @test prob1(readlines("data/3_test_2-2.txt")) == 2
    @test prob1(readlines("data/3_test_2-3.txt")) == 2
    @test prob1(readlines("data/3_test_2-4.txt")) == 2
    @test prob1(readlines("data/3_test_5.txt")) == 5
    @test prob1(readlines("data/3_test_30.txt")) == 30

    @test prob2(readlines("data/3-2_test_1-1.txt")) == 1
    @test prob2(readlines("data/3-2_test_1-2.txt")) == 1
    @test prob2(readlines("data/3-2_test_1-3.txt")) == 1 
    @test prob2(readlines("data/3-2_test_1-4.txt")) == 1
    @test prob2(readlines("data/3-2_test_5.txt")) == 5
    @test prob2(readlines("data/3-2_test_6-1.txt")) == 6
    @test prob2(readlines("data/3-2_test_6-2.txt")) == 6
    @test prob2(readlines("data/3-2_test_196.txt")) == 196
end


lines = readlines("data/3.txt")
println()
println("Solution 1: ", prob1(lines) )
print("btime 1: ")
@btime prob1($lines) 

println()
println("Solution 2: ", prob2(lines))
print("btime 2: ")
@btime prob2($lines)