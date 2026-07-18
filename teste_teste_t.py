from scipy.stats import ttest_ind


grupo_a = [100, 120, 110, 130, 125]

grupo_b = [90, 95, 100, 105, 98]


resultado = ttest_ind(
    grupo_a,
    grupo_b,
    equal_var=False
)


print("Estatística t:", resultado.statistic)

print("P-valor:", resultado.pvalue)