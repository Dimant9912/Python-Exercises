#ANTONIOU DIMITRIOS AM:3230011
from clock import *

#-------------------- Askisi 1 ----------------------------
class RomanCascadeCounter(CascadeCounter):
    """Metritis CascadeCounter me endei3eis me rwmaikous ari8mous."""
    def __str__(self):
        s, i, x = '', 0, self.value
        roman_10, roman_5 = 'IXCM', 'VLD'
        while x > 0:
            if i == 3:
                s = x * roman_10[i] + s
                break
        
            d = x % 10 
            if d == 9:
                s =  roman_10[i] + roman_10[i + 1] + s
            elif d == 4:
                s = roman_10[i] + roman_5[i] + s
            else:
                s = (d // 5) * roman_5[i] + (d % 5) * roman_10[i] + s

            x, i = x // 10, i + 1

        return (9 - len(s)) * '-' + s


class RomanClock(Clock):
    """Roloi me endei3eis me rwmaika noumera.

    >>> c = RomanClock(23, 59, 58)
    >>> str(c)
    '----XXIII:------LIX:----LVIII'
    >>> c.advance()
    >>> print(c)
    ----XXIII:------LIX:------LIX
    >>> c.advance()
    >>> print(c)
    ---------:---------:---------
    >>> c.advance()
    >>> print(c)
    ---------:---------:--------I
    >>> c.advance()
    >>> print(c)
    ---------:---------:-------II
    """
    def __init__(self, h, m, s):
        self._h = RomanCascadeCounter(None, 24, h)
        self._m = RomanCascadeCounter(self._h, 60, m)
        self._s = RomanCascadeCounter(self._m, 60, s)
    

#-------------------- Askisi 2 ----------------------------
class DayCounter(CyclicCounter):
    """Metritis hmeras.

    Paradeigmata:
    >>> d = DayCounter()
    >>> str(d)
    'Sunday'
    >>> d.advance()
    >>> print(d)
    Monday
    >>> d2 = DayCounter('Saturday')
    >>> str(d2)
    'Saturday'
    >>> d2.advance()
    >>> str(d2)
    'Sunday'
    >>> d2.advance()
    >>> str(d2)
    'Monday'
    """
    _days = ['Sunday', 'Monday', 'Tuesday', 'Wednesday',\
            'Thursday', 'Friday', 'Saturday']
    def __init__(self, day = 'Sunday'):
        CyclicCounter.__init__(self,len(self._days), self._days.index(day))

    def __str__(self):
        return self._days[self.value]


#-------------------- Askisi 3 ----------------------------
class DayClock(Clock):
    """Roloi me endei3h hmeras.

    >>> c = DayClock(23, 59, 58, 'Sunday')
    >>> str(c)
    '23:59:58 Sunday'
    >>> c.advance()
    >>> str(c)
    '23:59:59 Sunday'
    >>> c.advance()
    >>> str(c)
    '00:00:00 Monday'
    >>> c.advance()
    >>> str(c)
    '00:00:01 Monday'

    An paralhf8ei to onoma imeras (teleytaio orisma ston kataskeyasti)
    tote pairnei timi 'Sunday', px.:
    >>> c = DayClock(6, 35, 0)
    >>> print(c)
    06:35:00 Sunday
    """
    def __init__(self, h = 0, m = 0, s = 0, day = 'Sunday'):
        self._d = DayCounter(day)
        self._h = CascadeCounter(None, 24, h)
        self._m = CascadeCounter(self._h, 60, m)
        self._s = CascadeCounter(self._m, 60, s)

    def __str__(self):
        return f"{str(self._h):0>2}:{str(self._m):0>2}:{str(self._s):0>2} {str(self._d)}" 



#-------------------- Askisi 4 ----------------------------
class Timer(Clock):
    """Antistrofos xronometritis.

    >>> c = Timer(0, 0, 2)
    >>> str(c)
    '00:00:02'
    >>> c.advance()
    >>> str(c)
    '00:00:01'
    >>> c.advance()
    >>> str(c)
    '00:00:00'
    >>> c.advance()
    >>> str(c)
    'TI DI DI DI'
    >>> c.advance()
    >>> str(c)
    'TI DI DI DI'
    """
    """GRAPSTE TON KWDIKA SAS APO KATW."""
    def __init__(self, h=0, m = 0, s = 0):
        self._h = CyclicCounter(24, h)
        self._m = CyclicCounter(60, m)
        self._s = CyclicCounter(60, s)
        self._f = False                         # if timer is not finished

    def advance(self):
        if self._f:
           return
        
        if self._h == 0 and self._m == 0 and self._s == 0 :
            self._f = True                      # if timer is finished
            return
        
        if self._s > 0:
            self._s -= 1
        else:
            if self._m > 0:
                self._m -= 1
            else:
                if self._h > 0:
                    self._h -= 1

    def __str__(self):
        if self._f == True:
            return "TI DI DI DI"
        return f"{str(self._h).zfill(2)}:{str(self._m).zfill(2)}:{str(self._s).zfill(2)}"


