# Traceback and Repair Log
Traceback (most recent call last):
  File "C:\Users\USER\Downloads\lab01_student_starter\lab01-work\src\lab01.py", line 46, in <module>
    print(format_student_record("Lin", "eighty"))
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\USER\Downloads\lab01_student_starter\lab01-work\src\lab01.py", line 33, in format_student_record
    raise TypeError
TypeError

## Observation and exception type
錯誤: TypeError
觀察: ![alt text](image-1.png)
程式碼成功攔截score="eighty"
引發type error
## First relevant frame in my code
錯誤發生在 lab01.py 的第 33 行 raise TypeError
觸發此錯誤的源頭在同檔案的第 46 行：
print(format_student_record("Lin", "eighty"))

## Smallest reproducible case
format_student_record("Lin", "eighty")

## Hypothesis and evidence
Hypothesis : format_student_record 的第二參數應為int這裡卻是"eighty" type str ，函示偵測到score並非int丟出typeerror

evidence :Traceback顯示錯誤的源頭在第 46 行，傳入了字串 "eighty" 作為參數。隨後程式追蹤到函式內部的第 33 行，並執行了 raise TypeError
## Minimal repair and verification command

刪除暫時程式碼format_student_record("Lin", "eighty")

