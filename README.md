### Datasets in experiments:

```
[public real-world data]
	Voltage dataset: https://www.kaggle.com/datasets/graxlmaxl/identifying-the-physics-behind-an-electric-motor
	Price dataset: https://www.kaggle.com/datasets/mkechinov/ecommerce-behavior-data-from-multi-category-store
	Custom dataset: https://www.kaggle.com/datasets/zanjibar/100-million-data-csv
[synthetic data]
	Zipf dataset: built with MainForZipfDataTxt.java
	Lognormal dataset: built with MainForLognormalDataTxt.java
	Batched dataset: built with prepareUniform() in MainForKLL.java
```

### Out-of-database experiments:

Fig. 12(a)(b) about verifying analyses on batched duplicates

Fig. 12(a) about Average Error:

```
main.testError() in MainForKLL.java, MainForKLLDupliPair.java and MainForKLLDupliPairFT.java
```

Fig. 12(b) about Space Cost:

```
main.testM() in MainForKLL.java, MainForKLLDupliPair.java and MainForKLLDupliPairFT.java
```

Fig. 13,14 about verifying frequent items:

```
MainForFreqCountOfRealFrequency.java
	To obtain results on different datasets, change the parameter "dataType" in Line 236
```

Average Error in Fig. 15,16,18,19,20,21,22,23,24,25:

```
DD: main.testError() in MainForDD.java
DSS: main.testError() in MainForDSS.java
GK: main.testError() in MainForGK.java
TD: main.testError() in MainForTD.java
KLL: main.testError() in MainForKLL.java
Req: main.testError() in MainForReqSketch.java
DupliSketch: main.testError() in MainForKLLDupliPairFT.java

Select code in main() to change the parameters.
```

### In-database experiments:

Time cost in Fig. 12,15,16,17,18,19,20,21,22,23,24,25:

varyingUniform(), varyingBinning(), varyingGamma(), varyingSortingMethod(), varyingMemory(), varyingN(), varyingQueriedQuantile(), varyingZipf(), varyingLognormal(), varyingChangingTime(), varyingInputOrder() in DupliQuantile_CompareBaselinesIT.java in the branch of IoTDB:

```
https://github.com/Mr-Spade/iotdb/tree/research/dupli-quantile
```

### Appendix

See [Appendix](./Appendix.pdf) for proofs.
