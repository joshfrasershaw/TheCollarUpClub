import unittest,copy
from queueing import *
class Test(unittest.TestCase):
 def setUp(self):
    self.s={'mode':'review','baseline':['old'],'stories':{}}
    self.app='var ARTICLES=[{id:"old"},{"id":"one"},{id:"two"}];'
    self.assertEqual(discover(self.s,self.app),['one','two'])
    self.a=dict(scores=[25,20,20,15,5,5],digest='a'*64,reason='clear',layout='cover',checks=dict.fromkeys(CHECKS,True))
    self.b=dict(self.a,digest='b'*64)
 def go(self,evt,**kw): return transition(self.s,'one',evt,**kw)
 def test_safe(self):
    self.assertEqual(self.go('review',candidates=[self.a,self.b]),'ready')
    kw=dict(token='abc',digest='a'*64,live_article=True,feed_clear=True,queues_clear=True,current=True)
    with self.assertRaises(ValueError): self.go('reserve',**kw)
    self.s['mode']='live'
    for k,v in [('digest','b'*64),('queues_clear',False),('feed_clear',False),('live_article',False)]:
        with self.assertRaises(ValueError): self.go('reserve',**{**kw,k:v})
    self.go('reserve',**kw)
    with self.assertRaises(ValueError): self.go('reserve',**kw)
    self.go('receipt',token='abc',provider_id='id')
    with self.assertRaises(ValueError): self.go('verify',url='https://instagram.com/p/abc',matches=False)
    self.go('verify',url='https://instagram.com/p/abc',matches=True)
    self.go('metrics',day=7,values={'reach':10})
    self.assertEqual(discover(self.s,self.app),['two'])
 def test_stop(self):
    self.a['checks']['story_specific']=False
    self.assertEqual(self.go('review',candidates=[self.a,self.b]),'pending')
    self.assertEqual(self.go('review',candidates=[self.a]),'pending')
    self.assertEqual(self.go('review',candidates=[self.b]),'held')
    with self.assertRaises(ValueError): self.go('review',candidates=[self.a])
 def test_low(self):
    self.a['scores'][-1]=4
    self.assertEqual(self.go('review',candidates=[self.a,self.b]),'pending')
if __name__=='__main__': unittest.main()
