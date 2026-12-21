lst = [10,20,30]
tpl = (10, 20, 30)

lst[0] = 100
tpl[0] = 100

#line no 5 will raise error because we cannot assign/replace element in case of tuple
# once a it is created as it is immutable.