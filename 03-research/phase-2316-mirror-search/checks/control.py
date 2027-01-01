for K in (1, 2, 3, 17, 100, 1024):
    depths = []
    for k in range(K, 2*K+1):
        a, b, d = K, 2*K, 0
        while a < b:
            j = (a+b)//2
            if 2*j+1 < 2*k:
                a = j+1
            else:
                b = j
            d += 1
        assert a == k and d <= K.bit_length()
        depths.append(d)
    print(K, len(depths), max(depths))
