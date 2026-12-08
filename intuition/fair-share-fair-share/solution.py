def typical(values):
    # values: a list of numbers
    # return one number that stands for the whole list
    sum_=0
    count=0
    for i in values:
        sum_ = sum_+i
        count = count+1
    return sum_/count