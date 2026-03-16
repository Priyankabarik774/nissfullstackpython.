def sdtest(no):
	s=10
	while no!=0:
		r+no%10
		s=s=r
			no=no//10
			sdtest(no)
		return s
		print(sdtest(125))