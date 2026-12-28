import math

problem = input()

string = problem.split()


if len(string) == 3 :

    n1 = int(string[0])
    n2 = int(string[2])
    operator = string[1]    

    def two_digits(n1 , n2, operator) :
        if operator == "+" : 
            return n1 + n2
        
        elif operator == "-" :
            return n1 - n2
        
        elif operator == "÷" and n2 != 0  :
            return n1/n2
        
        elif operator == "x" :
            return n1*n2

        else : 
            return "invalid operator"

    ans = two_digits(n1 , n2 , operator)
    print(ans)


if len(string) == 4 :

    n1 = int(string[0])
    n2 = int(string[2])
    operator1= string[1]  
    operator2= string[3]

    def two_digits(n1 , n2, operator1 , operator2 ) :
        if operator1 == "+" : 
            return (n1+n2)  
        
        elif operator1 == "-" :
            return (n1-n2)
        
        elif operator1 == "÷" and n2 != 0  :
            return (n1/n2)
        
        elif operator1 == "x" :
            return (n1*n2)

        else : 
            return "invalid operator "
        

    ans = two_digits(n1 , n2 , operator1, operator2)
    print(ans)

if len(string) == 5 :

    n1 = int(string[0])
    n2 = int(string[2])
    n3 = int(string[4])
    operator1= string[1]  
    operator2= string[3]

    def three_digits(n1 , n2, n3, operator1 , operator2 ) :

        if operator1 or operator2 == "x" or "÷" : 

            high = ["x" , "÷"]
            

            if operator1 in high and operator2 not in high :    

                if operator1 == "x" :
                    first =  n1*n2
                    

                elif operator1 == "÷" and n2 != 0  : # add syntax error if someone divides by zero for now it says nothing 
                    first =  n1/n2
                    

                if operator2 == "+" :
                    ans = first + n3
                    return ans

                elif operator2 == "-" : 
                    ans = first - n3
                    return (ans)




            if operator1 not in high and operator2 in high  :

                if operator2 == "x" :
                    first =  n2*n3
                    

                elif operator2 == "÷" and n3 != 0 :
                    first =  n2/n3
                    
                
                if operator1 == "+" :
                    ans = n1+ first
                    return ans

                elif operator1 == "-" : 
                    ans = n1 - first
                    return(ans )           


            if operator1 in high and operator2 in high : 

                if operator1 == "x" and operator2 == "x" : 

                    ans = n1 * n2 * n3 
                    return ans

                elif operator1 == "x" and operator2 == "÷" and n3 != 0 :

                    first = n2/n3
                    ans = n1 * first
                    return ans

                elif operator1 == "÷" and operator2 == "x" and n2 != 0 :

                    first = n1/n2
                    ans = first * n3
                    return ans

                elif operator1 == "÷" and operator2 == "÷" and n2 != 0 and n3 != 0:
                
                    ans = n1 / n2 / n3 
                    return ans

            if operator1 == "+" and operator2 == "+" :
                ans = n1 + n2 + n3
                return ans
            
            elif operator1 == "-" and operator2 == "-" :
                ans = n1 - n2 - n3
                return ans

            elif operator1 == "+" and operator2 == "-" :
                first = n1 + n2 
                ans = first - n3
                return ans

            elif operator1 == "-" and operator2 == "+" :
                ans = n1 - n2 + n3
                return ans


    calculation = three_digits(n1 , n2 , n3 , operator1 , operator2  )
    print(calculation)
                



        