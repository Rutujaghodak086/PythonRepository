name=input("Enter Your Name...\n")
bday=input("Enter Your Birth Date...\n")
age=int(input("Enter Your Age...\n"))
fees=0
remainingFees=0
course="Not Selected"
cast="Not Selected"
payMode=0
amount=0


def print_receipt(name, bday, age, course, cast, fees, remainingFees, payMode, amount):
    course_name={1:"B.Tech", 2:"B.Sc", 3:"B.Com", 4:"B.A", 5:"BBA"}
    cast_name={1:"General", 2:"OBC", 3:"SC", 4:"ST"}
    payment_mode="Online" if payMode==1 else "Cash" if payMode==2 else "Not Selected"
    payment_type="One Time" if amount==1 else "Installment" if amount==2 else "Not Selected"

    print("\n" + "=" * 32)
    print("ADMISSION RECEIPT".center(32))
    print("=" * 32)
    print(f"Student Name   : {name}")
    print(f"Birth Date     : {bday}")
    print(f"Age            : {age}")
    print(f"Course         : {course_name.get(course, course)}")
    print(f"Cast           : {cast_name.get(cast, cast)}")
    print(f"Fees           : {fees}")
    print(f"Payment Mode   : {payment_mode}")
    print(f"Payment Type   : {payment_type}")
    print(f"Remaining Fees : {remainingFees}")
    print("=" * 32)


if age>=18 and age<=25:
    print("You are eligible for Admission...")
    marks=int(input("ENter Your Marks...\n"))
    if marks>=90:
        print("Your Marks are Excellent...\n")
        print("Enter Your Course...\n")
        print("1. B.Tech\n2. B.Sc\n3. B.Com\n4. B.A\n5. BBA")
        course=int(input("Enter Your Choice...\n"))
        if course==1:
            print("You are Admitted in B.Tech...\n")
            print("Enter Your Cast...\n")
            print("1.General\n2.OBC\n3.SC\n4.ST")
            cast=int(input("Enter Your Cast...\n"))
            if cast==1:
                fees=100000
                remainingFees=0
                print("Your Fees is 100000")
                print("You are Admitted in B.Tech with General Cast...")
                adhhaeNo=input("Enter Your Adhaar Number...\n")
                if len(adhhaeNo)==12:
                    print("Your Adhaar Number is Valid...")
                    print("Your Payment Mode...\n1. Online\n2. cash")
                    payMode=int(input("Enter Your Payment Mode...\n"))
                    if payMode==1:
                        amount=int(input("Your Paying Fees is One Time or Installment...\n1. One Time\n2. Installment"))
                        if amount==1:
                            print("You Pay One Time Fees of 100000")
                            print("Your Admission is Completed Successfully")
                        elif amount==2:
                            print("You Pay Installment Fees of 50000")
                            remainingFees=fees-50000
                            print(f"Your Remaining Fees is {remainingFees} please pay remaining fees as 15th October 2026")
                            print("Your Admission is Completed Successfully")
                        else:
                            print("Please Enter Valid Payment Option...")
                    elif payMode==2:
                        print("You Pay Cash Fees of 100000")
                        amount=int(input("Your Paying Fees is One Time or Installment...\n1. One Time\n2. Installment"))
                        if amount==1:
                            print("You Pay One Time Fees of 100000")
                            print("Your Admission is Completed Successfully")
                        elif amount==2:
                            print("You Pay Installment Fees of 50000")
                            remainingFees=fees-50000
                            print(f"Your Remaining Fees is {remainingFees} please pay remaining fees as 15th October 2026")
                            print("Your Admission is Completed Successfully")
                        else:
                            print("Please Enter Valid Payment Option...")
                    else:
                        print("Please Enter Valid Payment Mode...")
                else:
                    print("Your Adhaar Number is Invalid...")

            elif cast==2:
                fees=80000
                remainingFees=0
                print("Your Fees is 80000")
                print("You are Admitted in B.Tech with OBC Cast...")
                adhhaeNo=input("Enter Your Adhaar Number...\n")
                if len(adhhaeNo)==12:
                    print("Your Adhaar Number is Valid...")
                    print("Your Payment Mode...\n1. Online\n2. cash")
                    payMode=int(input("Enter Your Payment Mode...\n"))
                    if payMode==1:
                        amount=int(input("Your Paying Fees is One Time or Installment...\n1. One Time\n2. Installment"))
                        if amount==1:
                            print("You Pay One Time Fees of 80000")
                            print("Your Admission is Completed Successfully")
                        elif amount==2:
                            print("You Pay Installment Fees of 40000")
                            remainingFees=fees-40000
                            print(f"Your Remaining Fees is {remainingFees} please pay remaining fees as 15th October 2026")
                            print("Your Admission is Completed Successfully")
                        else:
                            print("Please Enter Valid Payment Option...")
                    elif payMode==2:
                        print("You Pay Cash Fees of 80000")
                        amount=int(input("Your Paying Fees is One Time or Installment...\n1. One Time\n2. Installment"))
                        if amount==1:
                            print("You Pay One Time Fees of 80000")
                            print("Your Admission is Completed Successfully")
                        elif amount==2:
                            print("You Pay Installment Fees of 40000")
                            remainingFees=fees-40000
                            print(f"Your Remaining Fees is {remainingFees} please pay remaining fees as 15th October 2026")
                            print("Your Admission is Completed Successfully")
                        else:
                            print("Please Enter Valid Payment Option...")
                    else:
                        print("Please Enter Valid Payment Mode...")
                else:
                    print("Your Adhaar Number is Invalid...")
            
            elif cast==3:
                fees=60000
                remainingFees=0
                print("Your Fees is 60000")
                print("You are Admitted in B.Tech with SC Cast...")
                adhhaeNo=input("Enter Your Adhaar Number...\n")
                if len(adhhaeNo)==12:
                    print("Your Adhaar Number is Valid...")
                    print("Your Payment Mode...\n1. Online\n2. cash")
                    payMode=int(input("Enter Your Payment Mode...\n"))
                    if payMode==1:
                        amount=int(input("Your Paying Fees is One Time or Installment...\n1. One Time\n2. Installment"))
                        if amount==1:
                            print("You Pay One Time Fees of 60000")
                            print("Your Admission is Completed Successfully")
                        elif amount==2:
                            print("You Pay Installment Fees of 30000")
                            remainingFees=fees-30000
                            print(f"Your Remaining Fees is {remainingFees} please pay remaining fees as 15th October 2026")
                            print("Your Admission is Completed Successfully")
                        else:
                            print("Please Enter Valid Payment Option...")
                    elif payMode==2:
                        print("You Pay Cash Fees of 60000")
                        amount=int(input("Your Paying Fees is One Time or Installment...\n1. One Time\n2. Installment"))
                        if amount==1:
                            print("You Pay One Time Fees of 60000")
                            print("Your Admission is Completed Successfully")
                        elif amount==2:
                            print("You Pay Installment Fees of 30000")
                            remainingFees=fees-30000
                            print(f"Your Remaining Fees is {remainingFees} please pay remaining fees as 15th October 2026")
                            print("Your Admission is Completed Successfully")
                        else:
                            print("Please Enter Valid Payment Option...")
                    else:
                        print("Please Enter Valid Payment Mode...")
                else:
                    print("Your Adhaar Number is Invalid...")

            elif cast==4:
                fees=40000
                remainingFees=0
                print("Your Fees is 40000")
                print("You are Admitted in B.Tech with ST Cast...")
                adhhaeNo=input("Enter Your Adhaar Number...\n")
                if len(adhhaeNo)==12:
                    print("Your Adhaar Number is Valid...")
                    print("Your Payment Mode...\n1. Online\n2. cash")
                    payMode=int(input("Enter Your Payment Mode...\n"))
                    if payMode==1:
                        amount=int(input("Your Paying Fees is One Time or Installment...\n1. One Time\n2. Installment"))
                        if amount==1:
                            print("You Pay One Time Fees of 40000")
                            print("Your Admission is Completed Successfully")
                        elif amount==2:
                            print("You Pay Installment Fees of 20000")
                            remainingFees=fees-20000
                            print(f"Your Remaining Fees is {remainingFees} please pay remaining fees as 15th October 2026")
                            print("Your Admission is Completed Successfully")
                        else:
                            print("Please Enter Valid Payment Option...")
                    elif payMode==2:
                        print("You Pay Cash Fees of 40000")
                        amount=int(input("Your Paying Fees is One Time or Installment...\n1. One Time\n2. Installment"))
                        if amount==1:
                            print("You Pay One Time Fees of 40000")
                            print("Your Admission is Completed Successfully")
                        elif amount==2:
                            print("You Pay Installment Fees of 20000")
                            remainingFees=fees-20000
                            print(f"Your Remaining Fees is {remainingFees} please pay remaining fees as 15th October 2026")
                            print("Your Admission is Completed Successfully")
                        else:
                            print("Please Enter Valid Payment Option...")
                    else:
                        print("Please Enter Valid Payment Mode...")
                else:
                    print("Your Adhaar Number is Invalid...")
            else:
                print("Please Enter Valid Cast...")
        if course==2:
            print("You are Admitted in B.Sc...")
            print("Enter Your Cast...\n")
            print("1.General\n2.OBC\n3.SC\n4.ST")
            cast=int(input("Enter Your Cast...\n"))
            if cast==1:
                fees=100000
                remainingFees=0
                print("Your Fees is 100000")
                print("You are Admitted in B.Tech with General Cast...")
                adhhaeNo=input("Enter Your Adhaar Number...\n")
                if len(adhhaeNo)==12:
                    print("Your Adhaar Number is Valid...")
                    print("Your Payment Mode...\n1. Online\n2. cash")
                    payMode=int(input("Enter Your Payment Mode...\n"))
                    if payMode==1:
                        amount=int(input("Your Paying Fees is One Time or Installment...\n1. One Time\n2. Installment"))
                        if amount==1:
                            print("You Pay One Time Fees of 100000")
                            print("Your Admission is Completed Successfully")
                        elif amount==2:
                            print("You Pay Installment Fees of 50000")
                            remainingFees=fees-50000
                            print(f"Your Remaining Fees is {remainingFees} please pay remaining fees as 15th October 2026")
                            print("Your Admission is Completed Successfully")
                        else:
                            print("Please Enter Valid Payment Option...")
                    elif payMode==2:
                        print("You Pay Cash Fees of 100000")
                        amount=int(input("Your Paying Fees is One Time or Installment...\n1. One Time\n2. Installment"))
                        if amount==1:
                            print("You Pay One Time Fees of 100000")
                            print("Your Admission is Completed Successfully")
                        elif amount==2:
                            print("You Pay Installment Fees of 50000")
                            remainingFees=fees-50000
                            print(f"Your Remaining Fees is {remainingFees} please pay remaining fees as 15th October 2026")
                            print("Your Admission is Completed Successfully")
                        else:
                            print("Please Enter Valid Payment Option...")
                    else:
                        print("Please Enter Valid Payment Mode...")
                else:
                    print("Your Adhaar Number is Invalid...")

            elif cast==2:
                fees=80000
                remainingFees=0
                print("Your Fees is 80000")
                print("You are Admitted in B.Tech with OBC Cast...")
                adhhaeNo=input("Enter Your Adhaar Number...\n")
                if len(adhhaeNo)==12:
                    print("Your Adhaar Number is Valid...")
                    print("Your Payment Mode...\n1. Online\n2. cash")
                    payMode=int(input("Enter Your Payment Mode...\n"))
                    if payMode==1:
                        amount=int(input("Your Paying Fees is One Time or Installment...\n1. One Time\n2. Installment"))
                        if amount==1:
                            print("You Pay One Time Fees of 80000")
                            print("Your Admission is Completed Successfully")
                        elif amount==2:
                            print("You Pay Installment Fees of 40000")
                            remainingFees=fees-40000
                            print(f"Your Remaining Fees is {remainingFees} please pay remaining fees as 15th October 2026")
                            print("Your Admission is Completed Successfully")
                        else:
                            print("Please Enter Valid Payment Option...")
                    elif payMode==2:
                        print("You Pay Cash Fees of 80000")
                        amount=int(input("Your Paying Fees is One Time or Installment...\n1. One Time\n2. Installment"))
                        if amount==1:
                            print("You Pay One Time Fees of 80000")
                            print("Your Admission is Completed Successfully")
                        elif amount==2:
                            print("You Pay Installment Fees of 40000")
                            remainingFees=fees-40000
                            print(f"Your Remaining Fees is {remainingFees} please pay remaining fees as 15th October 2026")
                            print("Your Admission is Completed Successfully")
                        else:
                            print("Please Enter Valid Payment Option...")
                    else:
                        print("Please Enter Valid Payment Mode...")
                else:
                    print("Your Adhaar Number is Invalid...")
            
            elif cast==3:
                fees=60000
                remainingFees=0
                print("Your Fees is 60000")
                print("You are Admitted in B.Tech with SC Cast...")
                adhhaeNo=input("Enter Your Adhaar Number...\n")
                if len(adhhaeNo)==12:
                    print("Your Adhaar Number is Valid...")
                    print("Your Payment Mode...\n1. Online\n2. cash")
                    payMode=int(input("Enter Your Payment Mode...\n"))
                    if payMode==1:
                        amount=int(input("Your Paying Fees is One Time or Installment...\n1. One Time\n2. Installment"))
                        if amount==1:
                            print("You Pay One Time Fees of 60000")
                            print("Your Admission is Completed Successfully")
                        elif amount==2:
                            print("You Pay Installment Fees of 30000")
                            remainingFees=fees-30000
                            print(f"Your Remaining Fees is {remainingFees} please pay remaining fees as 15th October 2026")
                            print("Your Admission is Completed Successfully")
                        else:
                            print("Please Enter Valid Payment Option...")
                    elif payMode==2:
                        print("You Pay Cash Fees of 60000")
                        amount=int(input("Your Paying Fees is One Time or Installment...\n1. One Time\n2. Installment"))
                        if amount==1:
                            print("You Pay One Time Fees of 60000")
                            print("Your Admission is Completed Successfully")
                        elif amount==2:
                            print("You Pay Installment Fees of 30000")
                            remainingFees=fees-30000
                            print(f"Your Remaining Fees is {remainingFees} please pay remaining fees as 15th October 2026")
                            print("Your Admission is Completed Successfully")
                        else:
                            print("Please Enter Valid Payment Option...")
                    else:
                        print("Please Enter Valid Payment Mode...")
                else:
                    print("Your Adhaar Number is Invalid...")

            elif cast==4:
                fees=40000
                remainingFees=0
                print("Your Fees is 40000")
                print("You are Admitted in B.Tech with ST Cast...")
                adhhaeNo=input("Enter Your Adhaar Number...\n")
                if len(adhhaeNo)==12:
                    print("Your Adhaar Number is Valid...")
                    print("Your Payment Mode...\n1. Online\n2. cash")
                    payMode=int(input("Enter Your Payment Mode...\n"))
                    if payMode==1:
                        amount=int(input("Your Paying Fees is One Time or Installment...\n1. One Time\n2. Installment"))
                        if amount==1:
                            print("You Pay One Time Fees of 40000")
                            print("Your Admission is Completed Successfully")
                        elif amount==2:
                            print("You Pay Installment Fees of 20000")
                            remainingFees=fees-20000
                            print(f"Your Remaining Fees is {remainingFees} please pay remaining fees as 15th October 2026")
                            print("Your Admission is Completed Successfully")
                        else:
                            print("Please Enter Valid Payment Option...")
                    elif payMode==2:
                        print("You Pay Cash Fees of 40000")
                        amount=int(input("Your Paying Fees is One Time or Installment...\n1. One Time\n2. Installment"))
                        if amount==1:
                            print("You Pay One Time Fees of 40000")
                            print("Your Admission is Completed Successfully")
                        elif amount==2:
                            print("You Pay Installment Fees of 20000")
                            remainingFees=fees-20000
                            print(f"Your Remaining Fees is {remainingFees} please pay remaining fees as 15th October 2026")
                            print("Your Admission is Completed Successfully")
                        else:
                            print("Please Enter Valid Payment Option...")
                    else:
                        print("Please Enter Valid Payment Mode...")
                else:
                    print("Your Adhaar Number is Invalid...")
            else:
                print("Please Enter Valid Cast...")
        if course==3:
            print("You are Admitted in B.Com...")
            print("Enter Your Cast...\n")
            print("1.General\n2.OBC\n3.SC\n4.ST")
            cast=int(input("Enter Your Cast...\n"))
            if cast==1:
                fees=100000
                remainingFees=0
                print("Your Fees is 100000")
                print("You are Admitted in B.Tech with General Cast...")
                adhhaeNo=input("Enter Your Adhaar Number...\n")
                if len(adhhaeNo)==12:
                    print("Your Adhaar Number is Valid...")
                    print("Your Payment Mode...\n1. Online\n2. cash")
                    payMode=int(input("Enter Your Payment Mode...\n"))
                    if payMode==1:
                        amount=int(input("Your Paying Fees is One Time or Installment...\n1. One Time\n2. Installment"))
                        if amount==1:
                            print("You Pay One Time Fees of 100000")
                            print("Your Admission is Completed Successfully")
                        elif amount==2:
                            print("You Pay Installment Fees of 50000")
                            remainingFees=fees-50000
                            print(f"Your Remaining Fees is {remainingFees} please pay remaining fees as 15th October 2026")
                            print("Your Admission is Completed Successfully")
                        else:
                            print("Please Enter Valid Payment Option...")
                    elif payMode==2:
                        print("You Pay Cash Fees of 100000")
                        amount=int(input("Your Paying Fees is One Time or Installment...\n1. One Time\n2. Installment"))
                        if amount==1:
                            print("You Pay One Time Fees of 100000")
                            print("Your Admission is Completed Successfully")
                        elif amount==2:
                            print("You Pay Installment Fees of 50000")
                            remainingFees=fees-50000
                            print(f"Your Remaining Fees is {remainingFees} please pay remaining fees as 15th October 2026")
                            print("Your Admission is Completed Successfully")
                        else:
                            print("Please Enter Valid Payment Option...")
                    else:
                        print("Please Enter Valid Payment Mode...")
                else:
                    print("Your Adhaar Number is Invalid...")

            elif cast==2:
                fees=80000
                remainingFees=0
                print("Your Fees is 80000")
                print("You are Admitted in B.Tech with OBC Cast...")
                adhhaeNo=input("Enter Your Adhaar Number...\n")
                if len(adhhaeNo)==12:
                    print("Your Adhaar Number is Valid...")
                    print("Your Payment Mode...\n1. Online\n2. cash")
                    payMode=int(input("Enter Your Payment Mode...\n"))
                    if payMode==1:
                        amount=int(input("Your Paying Fees is One Time or Installment...\n1. One Time\n2. Installment"))
                        if amount==1:
                            print("You Pay One Time Fees of 80000")
                            print("Your Admission is Completed Successfully")
                        elif amount==2:
                            print("You Pay Installment Fees of 40000")
                            remainingFees=fees-40000
                            print(f"Your Remaining Fees is {remainingFees} please pay remaining fees as 15th October 2026")
                            print("Your Admission is Completed Successfully")
                        else:
                            print("Please Enter Valid Payment Option...")
                    elif payMode==2:
                        print("You Pay Cash Fees of 80000")
                        amount=int(input("Your Paying Fees is One Time or Installment...\n1. One Time\n2. Installment"))
                        if amount==1:
                            print("You Pay One Time Fees of 80000")
                            print("Your Admission is Completed Successfully")
                        elif amount==2:
                            print("You Pay Installment Fees of 40000")
                            remainingFees=fees-40000
                            print(f"Your Remaining Fees is {remainingFees} please pay remaining fees as 15th October 2026")
                            print("Your Admission is Completed Successfully")
                        else:
                            print("Please Enter Valid Payment Option...")
                    else:
                        print("Please Enter Valid Payment Mode...")
                else:
                    print("Your Adhaar Number is Invalid...")

            elif cast==3:
                fees=60000
                remainingFees=0
                print("Your Fees is 60000")
                print("You are Admitted in B.Tech with SC Cast...")
                adhhaeNo=input("Enter Your Adhaar Number...\n")
                if len(adhhaeNo)==12:
                    print("Your Adhaar Number is Valid...")
                    print("Your Payment Mode...\n1. Online\n2. cash")
                    payMode=int(input("Enter Your Payment Mode...\n"))
                    if payMode==1:
                        amount=int(input("Your Paying Fees is One Time or Installment...\n1. One Time\n2. Installment"))
                        if amount==1:
                            print("You Pay One Time Fees of 60000")
                            print("Your Admission is Completed Successfully")
                        elif amount==2:
                            print("You Pay Installment Fees of 30000")
                            remainingFees=fees-30000
                            print(f"Your Remaining Fees is {remainingFees} please pay remaining fees as 15th October 2026")
                            print("Your Admission is Completed Successfully")
                        else:
                            print("Please Enter Valid Payment Option...")
                    elif payMode==2:
                        print("You Pay Cash Fees of 60000")
                        amount=int(input("Your Paying Fees is One Time or Installment...\n1. One Time\n2. Installment"))
                        if amount==1:
                            print("You Pay One Time Fees of 60000")
                            print("Your Admission is Completed Successfully")
                        elif amount==2:
                            print("You Pay Installment Fees of 30000")
                            remainingFees=fees-30000
                            print(f"Your Remaining Fees is {remainingFees} please pay remaining fees as 15th October 2026")
                            print("Your Admission is Completed Successfully")
                        else:
                            print("Please Enter Valid Payment Option...")
                    else:
                        print("Please Enter Valid Payment Mode...")
                else:
                    print("Your Adhaar Number is Invalid...")
            elif cast==4:
                fees=40000
                remainingFees=0
                print("Your Fees is 40000")
                print("You are Admitted in B.Tech with ST Cast...")
                adhhaeNo=input("Enter Your Adhaar Number...\n")
                if len(adhhaeNo)==12:
                    print("Your Adhaar Number is Valid...")
                    print("Your Payment Mode...\n1. Online\n2. cash")
                    payMode=int(input("Enter Your Payment Mode...\n"))
                    if payMode==1:
                        amount=int(input("Your Paying Fees is One Time or Installment...\n1. One Time\n2. Installment"))
                        if amount==1:
                            print("You Pay One Time Fees of 40000")
                            print("Your Admission is Completed Successfully")
                        elif amount==2:
                            print("You Pay Installment Fees of 20000")
                            remainingFees=fees-20000
                            print(f"Your Remaining Fees is {remainingFees} please pay remaining fees as 15th October 2026")
                            print("Your Admission is Completed Successfully")
                        else:
                            print("Please Enter Valid Payment Option...")
                    elif payMode==2:
                        print("You Pay Cash Fees of 40000")
                        amount=int(input("Your Paying Fees is One Time or Installment...\n1. One Time\n2. Installment"))
                        if amount==1:
                            print("You Pay One Time Fees of 40000")
                            print("Your Admission is Completed Successfully")
                        elif amount==2:
                            print("You Pay Installment Fees of 20000")
                            remainingFees=fees-20000
                            print(f"Your Remaining Fees is {remainingFees} please pay remaining fees as 15th October 2026")
                            print("Your Admission is Completed Successfully")
                        else:
                            print("Please Enter Valid Payment Option...")
                    else:
                        print("Please Enter Valid Payment Mode...")
                else:
                    print("Your Adhaar Number is Invalid...")
        if course==4:
            print("You are Admitted in B.A...")
            print("Enter Your Cast...\n")
            print("1.General\n2.OBC\n3.SC\n4.ST")
            cast=int(input("Enter Your Cast...\n"))
            if cast==1:
                fees=100000
                remainingFees=0
                print("Your Fees is 100000")
                print("You are Admitted in B.Tech with General Cast...")
                adhhaeNo=input("Enter Your Adhaar Number...\n")
                if len(adhhaeNo)==12:
                    print("Your Adhaar Number is Valid...")
                    print("Your Payment Mode...\n1. Online\n2. cash")
                    payMode=int(input("Enter Your Payment Mode...\n"))
                    if payMode==1:
                        amount=int(input("Your Paying Fees is One Time or Installment...\n1. One Time\n2. Installment"))
                        if amount==1:
                            print("You Pay One Time Fees of 100000")
                            print("Your Admission is Completed Successfully")
                        elif amount==2:
                            print("You Pay Installment Fees of 50000")
                            remainingFees=fees-50000
                            print(f"Your Remaining Fees is {remainingFees} please pay remaining fees as 15th October 2026")
                            print("Your Admission is Completed Successfully")
                        else:
                            print("Please Enter Valid Payment Option...")
                    elif payMode==2:
                        print("You Pay Cash Fees of 100000")
                        amount=int(input("Your Paying Fees is One Time or Installment...\n1. One Time\n2. Installment"))
                        if amount==1:
                            print("You Pay One Time Fees of 100000")
                            print("Your Admission is Completed Successfully")
                        elif amount==2:
                            print("You Pay Installment Fees of 50000")
                            remainingFees=fees-50000
                            print(f"Your Remaining Fees is {remainingFees} please pay remaining fees as 15th October 2026")
                            print("Your Admission is Completed Successfully")
                        else:
                            print("Please Enter Valid Payment Option...")
                    else:
                        print("Please Enter Valid Payment Mode...")
                else:
                    print("Your Adhaar Number is Invalid...")
            if cast==2:
                fees=80000
                remainingFees=0
                print("Your Fees is 80000")
                print("You are Admitted in B.Tech with OBC Cast...")
                adhhaeNo=input("Enter Your Adhaar Number...\n")
                if len(adhhaeNo)==12:
                    print("Your Adhaar Number is Valid...")
                    print("Your Payment Mode...\n1. Online\n2. cash")
                    payMode=int(input("Enter Your Payment Mode...\n"))
                    if payMode==1:
                        amount=int(input("Your Paying Fees is One Time or Installment...\n1. One Time\n2. Installment"))
                        if amount==1:
                            print("You Pay One Time Fees of 80000")
                            print("Your Admission is Completed Successfully")
                        elif amount==2:
                            print("You Pay Installment Fees of 40000")
                            remainingFees=fees-40000
                            print(f"Your Remaining Fees is {remainingFees} please pay remaining fees as 15th October 2026")
                            print("Your Admission is Completed Successfully")
                        else:
                            print("Please Enter Valid Payment Option...")
                    elif payMode==2:
                        print("You Pay Cash Fees of 80000")
                        amount=int(input("Your Paying Fees is One Time or Installment...\n1. One Time\n2. Installment"))
                        if amount==1:
                            print("You Pay One Time Fees of 80000")
                            print("Your Admission is Completed Successfully")
                        elif amount==2:
                            print("You Pay Installment Fees of 40000")
                            remainingFees=fees-40000
                            print(f"Your Remaining Fees is {remainingFees} please pay remaining fees as 15th October 2026")
                            print("Your Admission is Completed Successfully")
                        else:
                            print("Please Enter Valid Payment Option...")
                    else:
                        print("Please Enter Valid Payment Mode...")
                else:
                    print("Your Adhaar Number is Invalid...")
            if cast==3:
                fees=60000
                remainingFees=0
                print("Your Fees is 60000")
                print("You are Admitted in B.Tech with SC Cast...")
                adhhaeNo=input("Enter Your Adhaar Number...\n")
                if len(adhhaeNo)==12:
                    print("Your Adhaar Number is Valid...")
                    print("Your Payment Mode...\n1. Online\n2. cash")
                    payMode=int(input("Enter Your Payment Mode...\n"))
                    if payMode==1:
                        amount=int(input("Your Paying Fees is One Time or Installment...\n1. One Time\n2. Installment"))
                        if amount==1:
                            print("You Pay One Time Fees of 60000")
                            print("Your Admission is Completed Successfully")
                        elif amount==2:
                            print("You Pay Installment Fees of 30000")
                            remainingFees=fees-30000
                            print(f"Your Remaining Fees is {remainingFees} please pay remaining fees as 15th October 2026")
                            print("Your Admission is Completed Successfully")
                        else:
                            print("Please Enter Valid Payment Option...")
                    elif payMode==2:
                        print("You Pay Cash Fees of 60000")
                        amount=int(input("Your Paying Fees is One Time or Installment...\n1. One Time\n2. Installment"))
                        if amount==1:
                            print("You Pay One Time Fees of 60000")
                            print("Your Admission is Completed Successfully")
                        elif amount==2:
                            print("You Pay Installment Fees of 30000")
                            remainingFees=fees-30000
                            print(f"Your Remaining Fees is {remainingFees} please pay remaining fees as 15th October 2026")
                            print("Your Admission is Completed Successfully")
                        else:
                            print("Please Enter Valid Payment Option...")
                    else:
                        print("Please Enter Valid Payment Mode...")
                else:
                    print("Your Adhaar Number is Invalid...")
            if cast==4:
                fees=40000
                remainingFees=0
                print("Your Fees is 40000")
                print("You are Admitted in B.Tech with ST Cast...")
                adhhaeNo=input("Enter Your Adhaar Number...\n")
                if len(adhhaeNo)==12:
                    print("Your Adhaar Number is Valid...")
                    print("Your Payment Mode...\n1. Online\n2. cash")
                    payMode=int(input("Enter Your Payment Mode...\n"))
                    if payMode==1:
                        amount=int(input("Your Paying Fees is One Time or Installment...\n1. One Time\n2. Installment"))
                        if amount==1:
                            print("You Pay One Time Fees of 40000")
                            print("Your Admission is Completed Successfully")
                        elif amount==2:
                            print("You Pay Installment Fees of 20000")
                            remainingFees=fees-20000
                            print(f"Your Remaining Fees is {remainingFees} please pay remaining fees as 15th October 2026")
                            print("Your Admission is Completed Successfully")
                        else:
                            print("Please Enter Valid Payment Option...")
                    elif payMode==2:
                        print("You Pay Cash Fees of 40000")
                        amount=int(input("Your Paying Fees is One Time or Installment...\n1. One Time\n2. Installment"))
                        if amount==1:
                            print("You Pay One Time Fees of 40000")
                            print("Your Admission is Completed Successfully")
                        elif amount==2:
                            print("You Pay Installment Fees of 20000")
                            remainingFees=fees-20000
                            print(f"Your Remaining Fees is {remainingFees} please pay remaining fees as 15th October 2026")
                            print("Your Admission is Completed Successfully")
                        else:
                            print("Please Enter Valid Payment Option...")
                    else:
                        print("Please Enter Valid Payment Mode...")
                else:
                    print("Your Adhaar Number is Invalid...")
        if course==5:
            print("You are Admitted in B.Ed...")
            print("Enter Your Cast...\n")
            print("1.General\n2.OBC\n3.SC\n4.ST")
            cast=int(input("Enter Your Cast...\n"))
            if cast==1:
                fees=100000
                remainingFees=0
                print("Your Fees is 100000")
                print("You are Admitted in B.Tech with General Cast...")
                adhhaeNo=input("Enter Your Adhaar Number...\n")
                if len(adhhaeNo)==12:
                    print("Your Adhaar Number is Valid...")
                    print("Your Payment Mode...\n1. Online\n2. cash")
                    payMode=int(input("Enter Your Payment Mode...\n"))
                    if payMode==1:
                        amount=int(input("Your Paying Fees is One Time or Installment...\n1. One Time\n2. Installment"))
                        if amount==1:
                            print("You Pay One Time Fees of 100000")
                            print("Your Admission is Completed Successfully")
                        elif amount==2:
                            print("You Pay Installment Fees of 50000")
                            remainingFees=fees-50000
                            print(f"Your Remaining Fees is {remainingFees} please pay remaining fees as 15th October 2026")
                            print("Your Admission is Completed Successfully")
                        else:
                            print("Please Enter Valid Payment Option...")
                    elif payMode==2:
                        print("You Pay Cash Fees of 100000")
                        amount=int(input("Your Paying Fees is One Time or Installment...\n1. One Time\n2. Installment"))
                        if amount==1:
                            print("You Pay One Time Fees of 100000")
                            print("Your Admission is Completed Successfully")
                        elif amount==2:
                            print("You Pay Installment Fees of 50000")
                            remainingFees=fees-50000
                            print(f"Your Remaining Fees is {remainingFees} please pay remaining fees as 15th October 2026")
                            print("Your Admission is Completed Successfully")
                        else:
                            print("Please Enter Valid Payment Option...")
                    else:
                        print("Please Enter Valid Payment Mode...")
                else:
                    print("Your Adhaar Number is Invalid...")
            if cast==2:
                fees=80000
                remainingFees=0
                print("Your Fees is 80000")
                print("You are Admitted in B.Tech with OBC Cast...")
                adhhaeNo=input("Enter Your Adhaar Number...\n")
                if len(adhhaeNo)==12:
                    print("Your Adhaar Number is Valid...")
                    print("Your Payment Mode...\n1. Online\n2. cash")
                    payMode=int(input("Enter Your Payment Mode...\n"))
                    if payMode==1:
                        amount=int(input("Your Paying Fees is One Time or Installment...\n1. One Time\n2. Installment"))
                        if amount==1:
                            print("You Pay One Time Fees of 80000")
                            print("Your Admission is Completed Successfully")
                        elif amount==2:
                            print("You Pay Installment Fees of 40000")
                            remainingFees=fees-40000
                            print(f"Your Remaining Fees is {remainingFees} please pay remaining fees as 15th October 2026")
                            print("Your Admission is Completed Successfully")
                        else:
                            print("Please Enter Valid Payment Option...")
                    elif payMode==2:
                        print("You Pay Cash Fees of 80000")
                        amount=int(input("Your Paying Fees is One Time or Installment...\n1. One Time\n2. Installment"))
                        if amount==1:
                            print("You Pay One Time Fees of 80000")
                            print("Your Admission is Completed Successfully")
                        elif amount==2:
                            print("You Pay Installment Fees of 40000")
                            remainingFees=fees-40000
                            print(f"Your Remaining Fees is {remainingFees} please pay remaining fees as 15th October 2026")
                            print("Your Admission is Completed Successfully")
                        else:
                            print("Please Enter Valid Payment Option...")
                    else:
                        print("Please Enter Valid Payment Mode...")
                else:
                    print("Your Adhaar Number is Invalid...")

            elif cast==3:
                fees=60000
                remainingFees=0
                print("Your Fees is 60000")
                print("You are Admitted in B.Tech with SC Cast...")
                adhhaeNo=input("Enter Your Adhaar Number...\n")
                if len(adhhaeNo)==12:
                    print("Your Adhaar Number is Valid...")
                    print("Your Payment Mode...\n1. Online\n2. cash")
                    payMode=int(input("Enter Your Payment Mode...\n"))
                    if payMode==1:
                        amount=int(input("Your Paying Fees is One Time or Installment...\n1. One Time\n2. Installment"))
                        if amount==1:
                            print("You Pay One Time Fees of 60000")
                            print("Your Admission is Completed Successfully")
                        elif amount==2:
                            print("You Pay Installment Fees of 30000")
                            remainingFees=fees-30000
                            print(f"Your Remaining Fees is {remainingFees} please pay remaining fees as 15th October 2026")
                            print("Your Admission is Completed Successfully")
                        else:
                            print("Please Enter Valid Payment Option...")
                    elif payMode==2:
                        print("You Pay Cash Fees of 60000")
                        amount=int(input("Your Paying Fees is One Time or Installment...\n1. One Time\n2. Installment"))
                        if amount==1:
                            print("You Pay One Time Fees of 60000")
                            print("Your Admission is Completed Successfully")
                        elif amount==2:
                            print("You Pay Installment Fees of 30000")
                            remainingFees=fees-30000
                            print(f"Your Remaining Fees is {remainingFees} please pay remaining fees as 15th October 2026")
                            print("Your Admission is Completed Successfully")
                        else:
                            print("Please Enter Valid Payment Option...")
                    else:
                        print("Please Enter Valid Payment Mode...")
                else:
                    print("Your Adhaar Number is Invalid...")
            elif cast==4:
                fees=40000
                remainingFees=0
                print("Your Fees is 40000")
                print("You are Admitted in B.Tech with ST Cast...")
                adhhaeNo=input("Enter Your Adhaar Number...\n")
                if len(adhhaeNo)==12:
                    print("Your Adhaar Number is Valid...")
                    print("Your Payment Mode...\n1. Online\n2. cash")
                    payMode=int(input("Enter Your Payment Mode...\n"))
                    if payMode==1:
                        amount=int(input("Your Paying Fees is One Time or Installment...\n1. One Time\n2. Installment"))
                        if amount==1:
                            print("You Pay One Time Fees of 40000")
                            print("Your Admission is Completed Successfully")
                        elif amount==2:
                            print("You Pay Installment Fees of 20000")
                            remainingFees=fees-20000
                            print(f"Your Remaining Fees is {remainingFees} please pay remaining fees as 15th October 2026")
                            print("Your Admission is Completed Successfully")
                        else:
                            print("Please Enter Valid Payment Option...")
                    elif payMode==2:
                        print("You Pay Cash Fees of 40000")
                        amount=int(input("Your Paying Fees is One Time or Installment...\n1. One Time\n2. Installment"))
                        if amount==1:
                            print("You Pay One Time Fees of 40000")
                            print("Your Admission is Completed Successfully")
                        elif amount==2:
                            print("You Pay Installment Fees of 20000")
                            remainingFees=fees-20000
                            print(f"Your Remaining Fees is {remainingFees} please pay remaining fees as 15th October 2026")
                            print("Your Admission is Completed Successfully")
                        else:
                            print("Please Enter Valid Payment Option...")
                    else:
                        print("Please Enter Valid Payment Mode...")
                else:
                    print("Your Adhaar Number is Invalid...")
    else:
        print("Your Marks are Not Eligible for Admission...")    
else:
    print("You are Not Eligible for Admission...")

receipt_choice=input("Do you want a receipt?\n1. Yes\n2. No\n")
if receipt_choice=="1":
    print_receipt(name, bday, age, course, cast, fees, remainingFees, payMode, amount)

