import statsmodels.api as sm
import statsmodels.formula.api as smf
import pandas as pd

class Cointegration():

    def __init__(self, data: pd.DataFrame):
        self.data = data
        print(self.data)

    def fit(self, t1: str, t2:str):
        results = smf.ols(f'{t2} ~ {t1}', data=self.data).fit() # A - b B

        print(results.summary())
        return results
    
    def ADF(self):
        pass
