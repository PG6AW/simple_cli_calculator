def sumit(*nums):
    frc,nums_,numz,_nums,all_=list(),list(),list(),list(),True
    if "-" in str(nums[0]):
        for i in nums:
            if "-" not in str(i):
                all_=False
                break
    else:
        for i in nums:
            if "-" in str(i):
                all_=False
                break
    for i in nums:
        _c_,e_=0,False
        while "e" in str(i):
            i=float(i)
            i*=10
            _c_+=1
            e=True
            if _c_>50:
                break
        if e_:
            i=list(str(i))[::-1];i.insert(_c_,".");i="".join(i[::-1])
        if i=="0":
            i="0.0"
        if str(i)[0]=="." or ("-" in str(i) and str(i)[1]=="."):
            if "-" not in str(i):
                i="0"+str(i)
            else:
                i="-0"+str(i)[1:]
        if "." not in str(i):
            i=str(i)+".0"
        i=str(i)[::-1]
        for j in i:
            if j=="0":
                i=i[1:]
            else:
                i=i[::-1]
                break
        minus=False
        if "-" in str(i):
            minus=True
        if str(i)[::-1][0]==".":
            i=str(i)+"0"
        i=str(int(float(str(i)[:str(i).index(".")])))+str(i)[str(i).index("."):]
        if minus and "-" not in str(i):
            i="-"+i
        _nums.append(i)
        frc.append(len(str(i)[str(i).index(".")+1:]))
        i=list(str(i));i.remove(".");i="".join(i)
        nums_.append(i)
    c,the_num,deductible,deductibles=0,0,0,list()
    for i in nums_:
        if frc[c]<max(frc):
            i+="0"*(max(frc)-frc[c])
        if "-" in i:
            if i[1]=="0":
                i="-"+"700"+i[2:]
                len_z=0
            else:
                i="-"+"700"+i[1:]
                len_z=len(str(_nums[c])[1:str(_nums[c]).index(".")])
            deductibles.append(float(f"700{'0'*(len_z)}"))
        else:
            if i[0]=="0":
                i="9000000"+i[1:]
                len_z=0
            else:
                i="9000000"+i
                len_z=len(str(_nums[c])[:str(_nums[c]).index(".")])
            deductibles.append(float(f"-9000000{'0'*(len_z)}"))
        numz.append(int(i))
        c+=1
    for i in numz:
        the_num+=i
    the_num=list(str(the_num)[::-1]);the_num.insert(max(frc),".");the_num="".join(the_num[::-1])
    for i in deductibles:
        deductible+=i
    if all_:
        int_=float(str(the_num)[:str(the_num).index(".")]);int_=deductible+int_
        if ".0" not in str(int_):
            result=sumit(str(int_),str(the_num)[str(the_num).index("."):])
        else:
            result=str(int(int_))+str(the_num)[str(the_num).index("."):]
    else:
        if int(str(the_num)[str(the_num).index(".")+1:])==0:
            result=int(float(the_num)+deductible)
        else:
            if float(str(deductible)[1:])>float(str(the_num)):
                result=str(int(deductible)+int(float(str(the_num)[:str(the_num).index(".")]))+1)+"."+str(int(f'11{"0"*len(str(the_num)[str(the_num).index(".")+1:])}')-int(float(str(the_num)[str(the_num).index(".")+1:])))[2:]
                if "-" not in result:
                    result="-"+result
            elif float(str(deductible)[1:])==float(str(the_num)):
                result=f"0.{str(the_num)[str(the_num).index('.')+1:]}"
            else:
                result=f"{int(float(str(the_num)[:str(the_num).index('.')])+deductible)}.{str(the_num)[str(the_num).index('.')+1:]}"
    result=str(result)[::-1]
    for i in result:
        if i=="0" and "." in result:
            result=result[1:]
        else:
            result=result[::-1]
            break
    if result[::-1][0]==".":
        result+="0"
    return result



def multiplit(*nums):
    nums_,frc,result=list(),0,1
    for i in nums:
        _c_,e_=0,False
        while "e" in str(i):
            i=float(i)
            i*=10
            e_=True
            _c_+=1
            if _c_>50:
                break
        if e_:
            i=list(str(int(i)))[::-1];i.insert(_c_,".");i="".join(i[::-1])
        i=str(i)[::-1]
        for j in i:
            if j=="0" and "." in i:
                i=i[1:]
            else:
                i=i[::-1]
                break
        if "." not in i:
            i+="."
        frc+=len(i[i.index(".")+1:])
        i=list(i);i.remove(".");i="".join(i)
        nums_.append(int((i)))
        

    for i in nums_:
        result*=i
    result,neg_=str(result),False
    if "-" in str(result):
        neg_=True
    if neg_:
        result=str(result)[1:]
    if len(result)<frc:
        result="0"*(frc-len(result))+result
    result=list(str(result)[::-1]);result.insert(frc,".");result="".join(result)[::-1]
    if result[0]==".":
        result="0"+result
    if result[len(result)-1]==".":
        result+="0"
    if neg_:
        result="-"+result
    result=result[::-1]
    for i in result:
        if i=="0" and "." in result:
            result=result[1:]
        else:
            result=result[::-1]
            break
    if result[::-1][0]==".":
        result+="0"
    return result


def divdit(*nums):
    for i in range(len(nums)):
        if str(nums[i])=="":
            if i==0:
                n=float(0.0)
            elif i>0:
                n=float(1.0)    
        else:
            n=float(str(nums[i]))
        if i==0:
            #div_=float(multiplit(n,"1000000000000000"))
            div_=n
        else:
            if n==0:
                return "ZeroDivisionError: Division by Zero is not accepted!"
            div_/=n
    c=0
    while str(div_)[::-1][:2]!="0." and "e" in str(div_):
        div_*=10
        #div_=multiplit(div_,10)
        c+=1
        if c>70:
            break
    if str(div_)[::-1][:2]!="0.":
        c+=len(str(div_)[str(div_).index(".")+1:])
        div_=list(str(div_));div_.remove(".");div_=float("".join(div_))
    div_=list(str(int(div_)))[::-1];div_.insert(c,".");result="".join(div_[::-1])
    if "-" in result and result[0]!="-":
        result=list(result);result.remove("-");result="-"+"".join(result)
    while len(str(result)[str(result).index(".")+1:])<c:
        result=str(result)[:str(result).index(".")+1]+"0"+str(result)[str(result).index(".")+1:]
    if result[::-1][0]==".":
        result+="0"
    if result[0]==".":
        result="0"+result
    elif "-" in result and result[1]==".":
        result="-0"+result[1:]
    result=result[::-1]
    for i in result:
        if i=="0" and "." in result:
            result=result[1:]
        else:
            result=result[::-1]
            break
    if result[::-1][0]==".":
        result+="0"
    return result


def pwrit(*nums):
    nums_,ovrflw_=list(),False
    for i in range(len(nums)):
        if "e" not in str(nums[i]):
            nums_=nums
            e_=False
        else:
            e_=True
        i_,_c_=float(nums[i]),0
        while "e" in str(i_):
            i_*=10
            _c_+=1
            if _c_>50:
                break
        if e_:
            i_=list(str(int(i_)))[::-1];i_.insert(_c_,".");i_="".join(i_[::-1]);nums_+=[i_]
        if i==0:
            base=str(nums_[0])
            continue
        else:
            pwr=str(nums_[i])
            if "." not in pwr:
                pwr+=".0"
            if "-" in pwr:
                base=divdit("1",base)
                pwr=pwr[1:]
            if pwr[0]==".":
                pwr="0"+pwr
            p1=pwr[:pwr.index(".")];p2="0"+pwr[pwr.index("."):];pw1=1;pw2=float(base)**float(p2)
            if "j" in str(pw2):
                return f'Cannot do this to {pw2} as a complex number!'
            try:
                for n in range(int(p1)):
                    pw1=multiplit(pw1,base)
            except OverflowError:
                f_c,ovrflw_=0,True
                if "." in str(base):
                    base=float(base)
                    if str(base)[::-1][:2]!="0.":
                        f_c=len(str(base)[str(base).index(".")+1:])*int(p1)
                        base=list(str(base));base.remove(".");base="".join(base)
                    else:
                        base=int(base)
                pw1=int(base)**int(p1)
                if "." in str(pw2) and str(pw2)[::-1][:2]!="0.":
                    f_c+=len(str(pw2)[str(pw2).index(".")+1:])
                    pw2=list(str(pw2));pw2.remove(".");pw2="".join(pw2)
                    pw1=str(int(pw1)*int(float(pw2)))
                elif ("." in str(pw2) and str(pw2)[::-1][:2]=="0.") or "." not in str(pw2):
                    pw1=str(int(pw1)*int(float(pw2)));pw2=int(float(pw2))
                pw1=str(pw1)
                if f_c>0 and len(pw1)>f_c:
                    pw1=list(pw1[::-1]);pw1.insert(f_c,".");pw1="".join(pw1)[::-1]
                elif len(pw1)==f_c:
                    pw1="0."+pw1
                elif len(pw1)<f_c:
                    pw1="0."+f"{'0'*(f_c-len(pw1))}"+pw1
                elif f_c==0:
                    pw1=pw1+".0"
            if ovrflw_:
                base=pw1
            else:
                base=multiplit(str(pw1),str(pw2))+"0"
    result=base[::-1]
    for i in result:
        if i=="0" and "." in result:
            result=result[1:]
        else:
            result=result[::-1]
            break
    if result[::-1][0]==".":
        result+="0"
    return result


def calcit(str_:str):
    marks_=["^","*","×","x","X","•","·","/","÷","+","-"]
    if ("(" in str_ or ")" in str_) and str_.count("(")!=str_.count(")"):
        return "Error: Correct the Syntax first! one or a pair of parenthesis may have not been closed on either sides! Consider satisfying the condition and try again. "
    for i in str_:
        if i not in ["^","*","×","x","X","•","·","/","÷","+","-","1","2","3","4","5","6","7","8","9","0","(",")","."," "]:
            return f"Error: Invalid character(s) including '{i}' found in your statement!"
    if "^^" in str_ or "***" in str_ or "××" in str_ or "xx" in str_ or "XX" in str_ or "••" in str_ or "··" in str_ or "//" in str_ or "÷÷" in str_ or "+++" in str_ or "---" in str_ or ".." in str_:
        return "Error: Invalidly Chained/Repeated arithmetic operator signs found in your statement!"
    if "()" in str_:
        return "Error: Correct your statement! Spaces or a few null points detected. "
    if " " in str_:
        str_=list(str_)
        while " " in str_:
            str_.remove(" ")
        str_="".join(str_)
    while "**" in str_:
        try:
            for i in range(len(str_)):
                if str_[i:i+2]=="**":
                    str_=str_[:i]+"^"+str_[i+2:]
                    break
        except IndexError:
            break
    while "--" in str_:
        try:
            for i in range(len(str_)):
                if str_[i:i+2]=="--":
                    str_=str_[:i]+"+"+str_[i+2:]
                    break
        except IndexError:
            break
    while "-+" in str_:
        try:
            for i in range(len(str_)):
                if str_[i:i+2]=="-+":
                    str_=str_[:i]+"-"+str_[i+2:]
                    break
        except IndexError:
            break
    while "+-" in str_:
        try:
            for i in range(len(str_)):
                if str_[i:i+2]=="+-":
                    str_=str_[:i]+"-"+str_[i+2:]
                    break
        except IndexError:
            break
    while "++" in str_:
        try:
            for i in range(len(str_)):
                if str_[i:i+2]=="++":
                    str_=str_[:i]+"+"+str_[i+2:]
                    break
        except IndexError:
            break
    if f"-("==str_[:2]:
        str_=f"-1*"+str_[1:]
    for i in marks_:
        if i!="-" and i!="+":
            if f"{i})" in str_ or f"({i}" in str_ or str_[0]==i or str_[::-1][0]==i:
                return "Error: Double-check for the operator signs before retry! (*Never to be used before or after numbers, but only in the middle of them.)"
            for j in marks_:
                if f"{i}{j}" in str_ and j!="-":
                    return "Error: Arithmetic operators cannot come right after one another!"
    while str_[::-1][0]=="-" or str_[::-1][0]=="+":
        str_=str_[:len(str_)-1]
    while str_[0]=="+":
        str_=str_[1:]
    _indx,cp,cm=0,str_.count("+"),str_.count("-")
    if str_[0]=="-":
        cm-=1
    while _indx<len(str_):
        try:
            if str_[_indx] not in marks_ and str_[_indx]!="(" and str_[_indx+1]=="(":
                str_=list(str_);str_.insert(_indx+1,"*");str_="".join(str_)
            if str_[_indx]=="-" and str_.count("+")-cp<cm and str_[_indx-1] not in marks_ and str_[_indx+1] not in marks_ and _indx!=0:
                str_=list(str_);str_.insert(_indx,"+");str_="".join(str_)
            if str_[_indx]==")" and str_[_indx+1]!=")" and str_[_indx+1] not in marks_:
                str_=list(str_);str_.insert(_indx+1,"*");str_="".join(str_)
            _indx+=1
        except IndexError: break
    str_,_str,_str_=str(str_),str(str_),str(str_)
    while "(" in _str_:
        c1,c2,_c,c_,inn=0,0,-1,-1,""
        for i in _str_:
            if c1<1:
                _c+=1
            if c2<=c1:
                c_+=1
            if i=="(":
                c1+=1
            elif i==")":
                c2+=1
            if c1==c2 and c1!=0:
                _str=_str_[_c+1:c_]
                inn=calcit(_str)
                _str_=_str_[:_c]+inn+_str_[c_+1:]
                break
    marks_.remove("-")
    for m_ in marks_:
        while m_ in _str_:
            a,b=0,0
            for i in range(len(_str_)):
                if _str_[i]==m_:
                    break
            for j in _str_[i+1:]:
                if j in marks_:
                    break
                else:
                    a+=1
            for j in _str_[:i][::-1]:
                if j in marks_:
                    break
                else:
                    b+=1
            n1,n2=calcit(_str_[i-b:i]),calcit(_str_[i+1:a+i+1])
            if m_=="^":
                rpl_=pwrit(n1,n2)
            if m_=="*" or m_=="×" or m_=="x" or m_=="X" or m_=="•" or m_=="·":
                rpl_=multiplit(n1,n2)
            if m_=="/" or m_=="÷":
                rpl_=divdit(n1,n2)
            if m_=="+":
                rpl_=sumit(n1,n2)
            _str_=_str_[:i-b]+rpl_+_str_[i+a+1:]
    if "e" in _str_:
        frcount=0
        while _str_[::-1][:2]!="0.":
            _str_=str(float(_str_)*10)
            frcount+=1
        _str_=list(str(int(float(_str_))))[::-1];_str_.insert(frcount,".");_str_="".join(_str_)[::-1]
    if "." not in _str_:
        _str_+=".0"
    if _str_[::-1][0]==".":
        _str_+="0"
    result=_str_
    return result



def cli_calculator():
    print("Calculator Started ... (*Enter 'C' for clean state) \n\n")
    result="》"
    while True:
        result+=input(f"{result}")
        if "end" in result or "End" in result or "END" in result:
            return
        print()
        if "》 " in result or "》"==result:
            result="》0"
        while "》" in result:
            result=result[1:]
        result=calcit(result)
        if "C" in result or "c" in result:
            result="》"

cli_calculator()
