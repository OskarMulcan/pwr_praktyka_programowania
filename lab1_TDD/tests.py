import unittest
from main import *

class TestMyMethods(unittest.TestCase):
    def testAdd(self):
        self.assertEqual(Add("1,2"),3)
        self.assertEqual(Add("5,6"),11)
        self.assertEqual(Add("45,2"),47)
    def testEmpty(self):
        self.assertEqual(Add(""),0)
    def testOneDigit(self):
        self.assertEqual(Add("1"),1)
    def testManyNums(self):
        self.assertEqual(Add("4,5,2,6,8,9,0,-20"),8)
    def testError(self):
        self.assertEqual(Add("test,12,rava,34"),ValueError)
        self.assertEqual(Add("1 2 3 4 5 6 7 8"),ValueError)
        self.assertEqual(Add(1,2,3,4,5,6,7),ValueError)
    
unittest.main()