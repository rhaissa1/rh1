    # ganme secret number

    secret_number = 111
    tebakan = int(input("Tebak Angka:"))

    while secret_number != tebakan:
        print("Haha.. kamu terjebak dalam looping selamanya")
        print("coba tebak lagi")
        tebakan = int(input("Tebak Angka:"))

    print("selamatt anda benar")