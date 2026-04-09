# If al is more than 0, ckd is true
# otherwise, ckd is false.

# If pcv is less than 40, ckd is true
# otherwise, ckd is false.

def human_classify(al, pcv): 
    # if bgr > 150:
    #     return 'ckd'

    if pcv >= 40:
        return 'notckd'

    elif al == 0:
        return 'notckd'
    
    else:
        return 'ckd'