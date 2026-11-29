import sys
print(sys.version)
try:
    import pandas
    print("pandas", pandas.__version__)
except Exception as e:
    print("no pandas", e)
