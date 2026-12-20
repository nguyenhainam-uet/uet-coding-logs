def sap_xep_dac_biet(arr):
    chan=[x for x in arr if x % 2 == 0]
    le=[x for x in arr if x % 2 != 0]
    chan.sort()
    le.sort(reverse=True)
    return chan + le
arr=eval(input())
print(sap_xep_dac_biet(arr))
