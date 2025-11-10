from statistics import mean

Estimates = [11,54,35,70,80,50,10,20,90,40] #len= total no. of values= 10
Estimates.sort() #bydefault in ascending order
trim_value=int(0.1*len(Estimates)) #10% trimming of smallest value
Estimates=Estimates[trim_value:] 
Estimates=Estimates[:len(Estimates)-trim_value]

print(mean(Estimates))
