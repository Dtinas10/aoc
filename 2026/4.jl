using Test
using BenchmarkTools

function parsing(lines)
    return split(lines,"")
end

function rbe(s)
    if s == repeat("?",length(s))
        return ""
    end
    for (idx,l) in enumerate(reverse(s))
        if l != '?'
            s = s[1:(length(s)-idx+1)]
            break 
        end
    end
    for (idx,l) in enumerate(s)
        if l != '?'
            s = s[idx:end] 
            break
        end
    end
    return s
end


function cqm(s)
    idxs = []
    for (idx,i) in enumerate(s)
        if i == '?'
            push!(idxs,idx)
        end
    end
    return idxs
end

function verify(a,b)
    # for (id, l) in enumerate(a)
    #     if l != '?' && b[id] != '?' && l != b[id]
    #         return false
    #     end
    # end
    # return true
    for (a_,b_) in zip(a,b)
        if a_ != '?' && b_ != '?' && a_ != b_
            return false
        end
    end
    return true
end

function aaa(vs)
    for (idx,v1) in enumerate(vs)
        for idx2 in idx:size(vs)[1]
            if !verify(v1,vs[idx2])
                return true
            end
        end
    end 
    return false
end

function longseq(s)
    # println(length(s))
    if length(s) == 0
        return 1
    end
    @views for seq in 1:length(s) #size of seq
        a =  s[1:seq]

        vs =[a]
        for id in (seq+1):seq:length(s)
            if (id+seq)> length(s)
                b = s[id:end]#*repeat("?",seq-length( s[id:end]))
            else
                b=  s[id:(id+seq-1)]
            end  

            push!(vs,b)
        end   
        if !aaa(vs)
            return seq
        end
    end
    return length(s)
end

function prob1(lines)
    d = 0
    for l1 in lines
        d += longseq(rbe(l1))
    end
    return d
end

function prob2(lines)
    # println(join(lines))
    # println(rbe(join(lines)))
    return longseq(rbe(join(lines)))
end


@testset "test data" begin     
    @test  prob1(readlines("data/4_test.txt")) == 16
    @test  prob2(readlines("data/4-2_test.txt")) == 16
end


lines = readlines("data/4.txt")
println()
println("Solution 1: ", prob1(lines) ) #7920
print("btime 1: ")
@btime prob1($lines) 

println()
println("Solution 2: ", prob2(lines)) #1912
print("btime 2: ")
@btime prob2($lines)