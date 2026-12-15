"""CPU-only exercises; Python standard library."""
import math

def dot(a,b):
    assert len(a)==len(b)
    return sum(x*y for x,y in zip(a,b))

def cosine(a,b):
    return dot(a,b)/math.sqrt(dot(a,a)*dot(b,b))

def masked_mean(h,mask):
    n=sum(mask)
    assert n > 0
    return [sum(row[i]*m for row,m in zip(h,mask))/n for i in range(len(h[0]))]

def log_softmax(z):
    m=max(z)
    lse=m+math.log(sum(math.exp(x-m) for x in z))
    return [x-lse for x in z]

def maxsim(q,d):
    return sum(max(dot(x,y) for y in d) for x in q)

def dcg(rels):
    return sum((2**r-1)/math.log2(i+2) for i,r in enumerate(rels))

def main():
    assert masked_mean([[1,0],[0,2],[8,8]],[1,1,0]) == [.5,1.]
    assert math.isclose(cosine([1,0],[2,0]),1)
    lp=log_softmax([1002,1001,1000])
    assert math.isclose(sum(map(math.exp,lp)),1,abs_tol=1e-12)
    assert maxsim([[1,0],[0,1]],[[1,0],[0,1]])==2
    rels=[0,3,1]
    ndcg=dcg(rels)/dcg(sorted(rels,reverse=True))
    assert 0<ndcg<1
    print("loss", -lp[0], "nDCG", ndcg)
if __name__=="__main__":
    main()
