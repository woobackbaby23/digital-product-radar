from decimal import Decimal as D, ROUND_HALF_UP
import unittest

def cents(x): return x.quantize(D("0.01"), rounding=ROUND_HALF_UP)
def proceeds(price, ad="0"):
    p = D(price)
    return p - cents(p*D(".065")) - cents(p*D(".03")+D(".25")) - D(".20") - cents(p*D(ad))

class Arithmetic(unittest.TestCase):
    def test_scores(self):
        rows = [([0,0,8,9,10,10],37),([0,0,8,10,9,9],36),([0,0,5,8,10,9],32),([0,0,5,8,8,8],29),([0,0,0,0,10,9],19)]
        for scores,total in rows:
            self.assertEqual(sum(scores),total)
            self.assertTrue(all(0<=x<=m for x,m in zip(scores,[25,20,20,15,10,10])))
        self.assertEqual([t for _,t in rows],sorted((t for _,t in rows),reverse=True))
    def test_fees(self):
        for p,base,ads in [("14.99","13.12","10.87"),("12.99","11.31","9.36"),("19.99","17.64","14.64"),("9.99","8.59","7.09")]:
            self.assertEqual(proceeds(p),D(base))
            self.assertEqual(proceeds(p,".15"),D(ads))
if __name__ == "__main__": unittest.main()
