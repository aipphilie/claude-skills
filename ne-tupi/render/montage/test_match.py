import unittest
from PIL import Image, ImageDraw
from match import match_cut

class Match(unittest.TestCase):
    def test_shared_mark(self):
        a,b=(Image.new('RGB',(300,200),'white') for _ in range(2))
        left,right=(66,140,40),(190,60,70)
        for frame,(x,y,d) in [(a,left),(b,right)]:
            r=d/2
            ImageDraw.Draw(frame).ellipse((x-r,y-r,x+r,y+r),'red')
        self.assertIs(match_cut(a,b,0,left,right),a)
        self.assertIs(match_cut(a,b,1,left,right),b)
        for n in range(61):
            card=match_cut(a,b,n/60,left,right)
            self.assertEqual(card.getchannel('R').getextrema(),(255,255))
            if n in (29,30):
                self.assertEqual(card.getpixel((150,100)),(255,0,0))
                width=sum(card.getpixel((i,100))[1]<128 for i in range(300))
                self.assertAlmostEqual(width,158,delta=6)
