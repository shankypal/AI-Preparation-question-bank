"""Synthetic controlled experiments, CPU only. Python 3.14, sklearn 1.9.1, PyTorch 2.15."""
import numpy as np
import torch
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.metrics import average_precision_score, brier_score_loss
from sklearn.calibration import calibration_curve
from torch.nn.functional import scaled_dot_product_attention as attention

def fraud():
    # Cohorts represent accounts entering in three successive periods.
    gen = np.random.default_rng(8)
    ids = np.repeat(np.arange(900), 4)
    x = gen.normal(size=(len(ids), 4))
    y = (x[:,0] + 0.8*x[:,1] + gen.normal(size=len(ids)) > 2.1).astype(int)
    train, val, test = ids<500, (ids>=500)&(ids<700), ids>=700
    assert not set(ids[train]) & set(ids[test])
    for model in (LogisticRegression(),HistGradientBoostingClassifier(max_iter=30,random_state=5)):
        p=make_pipeline(StandardScaler(),model).fit(x[train],y[train])
        def loss(scores,labels,t):
            return int(2*((scores>=t)&(labels==0)).sum()+100*((scores<t)&(labels==1)).sum())
        v=p.predict_proba(x[val])[:,1]
        t=min([.01,.02,.05,.10,.2,.5],key=lambda a:loss(v,y[val],a))
        pred=p.predict_proba(x[test])[:,1]
        print(type(model).__name__,"frozen threshold",t,"AP",round(average_precision_score(y[test],pred),3),
              "Brier",round(brier_score_loss(y[test],pred),3))
        observed, predicted = calibration_curve(y[test],pred,n_bins=4,strategy="quantile")
        print("predicted vs observed",list(zip(predicted.round(3).tolist(),observed.round(3).tolist())))
        for cohort in (x[test,3]<0,x[test,3]>=0):
            s,l=pred[cohort],y[test][cohort]
            print("cohort n",len(l),"cost vs default",loss(s,l,t),loss(s,l,.5))

def mask():
    torch.manual_seed(7)
    x=torch.randn(2,2,5,4)
    y=x.clone()
    y[:,:,4,:]+=2
    z=x.clone()
    z[1,:,0,:]+=3
    valid=torch.tensor([[1,1,1,1,1],[0,1,1,1,1]],dtype=torch.bool)
    # Boolean True allows attention in functional SDPA.
    keep=torch.ones(5,5,dtype=torch.bool).tril()[None,None,:,:] & valid[:,None,None,:]
    head=torch.randn(8,10)
    def logits(q,mask):
        out=attention(q,q,q,attn_mask=mask,dropout_p=0.0)
        return out.transpose(1,2).reshape(2,5,8) @ head
    baseline=logits(x,keep)
    torch.testing.assert_close(baseline[:,:4],logits(y,keep)[:,:4])
    torch.testing.assert_close(baseline[1,1:],logits(z,keep)[1,1:])
    assert not torch.allclose(logits(x,None)[:,:4],logits(y,None)[:,:4])
    print("causal and padding invariance passed, unmasked control changed")

def preference():
    rewards=np.array([[1.,1.,0.,0.],[1.,1.,1.,1.]])
    centered=rewards-rewards.mean(axis=1,keepdims=True)
    relative=centered/(rewards.std(axis=1,keepdims=True)+1e-8)
    assert np.allclose(relative[1],0)
    print("illustrative group advantages",relative.round(3).tolist())

def retrieval():
    query=np.eye(2)
    docs=[np.array([[1.,0.],[0.,1.]]),np.array([[1.,0.],[1.,0.]])]
    score=lambda d:float((query@d.T).max(axis=1).sum())
    assert [score(d) for d in docs]==[2.,1.]
    print("MaxSim", [score(d) for d in docs])

if __name__=="__main__":
    torch.set_num_threads(1)
    fraud()
    mask()
    preference()
    retrieval()
