import sys
import traceback

def get_err_info():
    _,_,exec_tb=sys.exc_info()
    print(exec_tb)
    #extract last frame of traceback
    summary=traceback.extract_tb(exec_tb)[-1]
    return summary.name , summary.lineno

def divide(a,b):
    try:
       return a/b

    except Exception as e:
        func_name, line_no=get_err_info()
        print(f"----Error detected")
        print(f"function name : {func_name}")
        print(f"line no:{line_no}")
        return None
    
divide(2,0)
    
