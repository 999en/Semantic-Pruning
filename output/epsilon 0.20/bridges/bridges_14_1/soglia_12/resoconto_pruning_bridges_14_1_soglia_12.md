# Potatura semantica delle RFD — bridges_14_1, soglia di scoperta X=12

Metodo: implicazione reciproca sui donatori ammessi. Il confronto tra due regole è ristretto alle coppie in cui tutti gli attributi del LHS di entrambe sono presenti: un valore mancante su un attributo differenziale non penalizza l'equivalenza. La rappresentante è scelta con i due soli criteri del cluster (LHS minimo, regola centrale).

## Configurazione

- File RFD: `output_false_12_bridges.csv`
- Dataset: `bridges_14_1.csv`
- Tolleranza sulle coperture: epsilon = 0.2
- Raggruppamento: stesso RHS e stessa soglia RHS (la soglia 0 resta isolata); in questa prima esecuzione le fasce vicine non sono unite.

## Riepilogo

| metrica | valore |
|---|---:|
| RFD iniziali | 14711 |
| RFD dopo il pruning | 12552 |
| RFD rimosse | 2159 |
| Riduzione | 14.7% |
| Gruppi (RHS, soglia RHS) | 55 |
| Cluster totali | 12552 |
| Cluster con più di una RFD | 185 |
| Cluster da una sola RFD | 12367 |
| RFD con donor set vuoto (non fuse) | 12278 |
| Stima del fattore quadratico (iniziali/finali)^2 | 1.37x |

## Lettura del risultato

La riduzione è 14.7% (2159 regole su 14711). Le regole con donor set vuoto non hanno una copertura definita e restano singleton; per questo una parte delle regole non viene fusa. Non c'è nessun filtro di supporto: dentro ogni cluster la rappresentante è scelta solo con i due criteri (LHS minimo e regola centrale).
Nei 185 cluster fusi la copertura reciproca minima è 0.8000, sopra la soglia 0.80.

## Esempio del Criterio 1 — eliminazione delle condizioni ridondanti

Gruppo: RHS=SPAN, soglia RHS=6. Cluster di 3 regole; rappresentante scelta: #10518 `SPAN <- (LENGTH<=120, LOCATION<=3, PURPOSE<=6) [RHS<=6]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 10374 | `SPAN <- (ID<=3, LENGTH<=120, LOCATION<=3, PURPOSE<=6) [RHS<=6]` | 4 | 9 | 0.0000 | 0.0000 | condizione ridondante (1 attributo/i in più del rappresentante) |
| 10518 | `SPAN <- (LENGTH<=120, LOCATION<=3, PURPOSE<=6) [RHS<=6]` | 3 | 9 | 0.0000 | 0.0000 | **rappresentante** |

La regola #10374 ha 4 attributi LHS contro 3 di #10518, ma ammette gli stessi donatori (distanza 0.0000, quindi copertura 100%). L'attributo in più non discrimina nulla: è condizione ridondante. Il Criterio 1 tiene la regola più sintetica.

## Esempio del Criterio 2 — eliminazione degli estremi e regola centrale

Gruppo: RHS=SPAN, soglia RHS=6. Cluster di 3 regole; rappresentante scelta: #10327 `SPAN <- (ID<=1, LENGTH<=120, PURPOSE<=6, TYPE<=7) [RHS<=6]`.

| # | regola | attributi LHS | donatori | somma distanze | distanza dal rappresentante | esito |
|---:|---|---:|---:|---:|---:|---|
| 10327 | `SPAN <- (ID<=1, LENGTH<=120, PURPOSE<=6, TYPE<=7) [RHS<=6]` | 4 | 5 | 0.2000 | 0.0000 | **rappresentante** |
| 10373 | `SPAN <- (ID<=1, LENGTH<=120, LOCATION<=12, PURPOSE<=6) [RHS<=6]` | 4 | 4 | 0.4000 | 0.2000 | sbilanciata (somma distanze 0.4000 contro 0.2000) |

Tra le regole rimaste a parità di dimensionalità (2 attributi), #10327 ha la somma di distanze minima (0.2000). Le regole con lo stesso insieme LHS del rappresentante hanno lo stesso punteggio: sono comportamentalmente identiche e, a parità, si tiene la prima. Gli estremi (#110, #111, #114 nel cluster) hanno punteggi più alti; il più sbilanciato è #10373 (0.4000). L'insieme esatto degli attributi degli estremi può essere diverso (#110/#111 usano addr e name, #114 usa city e name): il cluster è comportamentale, quindi il Criterio 2 misura la distanza, non l'identità sintattica.

## Elenco dei cluster con più di una regola

| gruppo | rappresentante | regole rimosse | motivi |
|---|---|---|---|
| RHS=LENGTH, soglia 80 | #5884 `LENGTH <- (ERECTED<=0, LANES<=1.2, LOCATION<=4, PURPOSE<=6, SPAN<=5) [RHS<=80]` | #5852 | condizione ridondante × 1 |
| RHS=LENGTH, soglia 30 | #5914 `LENGTH <- (CLEAR-G<=12, ERECTED<=0, LOCATION<=4, PURPOSE<=6, SPAN<=5) [RHS<=30]` | #5915 | condizione ridondante × 1 |
| RHS=LENGTH, soglia 20 | #5982 `LENGTH <- (CLEAR-G<=12, ERECTED<=0, LOCATION<=4, PURPOSE<=6, SPAN<=5, T-OR-D<=12) [RHS<=20]` | #5921, #5968, #5969 | condizione ridondante × 3 |
| RHS=LANES, soglia 1 | #6171 `LANES <- (ERECTED<=11, LENGTH<=20, SPAN<=5) [RHS<=1]` | #6173, #6174, #6176, #6177, #6178, #6183, #6184, #6185, #6186, #6187, #6188, #6191, #6192, #6193, #6196, #6197, #6198, #6200, #6205, #6206, #6207, #6219, #6222, #6223, #6224, #6225, #6226, #6229, #6231, #6232, #6235, #6239, #6241, #6242, #6243, #6244, #6245, #6249, #6251, #6252, #6253, #6254, #6256, #6257, #6258, #6260, #6263, #6264, #6268, #6269, #6272, #6274, #6275, #6282, #6285, #6287, #6291, #6292, #6293, #6294, #6296, #6297, #6299, #6311, #6312, #6313, #6314, #6315, #6316, #6317, #6318, #6320, #6324, #6326, #6327, #6328, #6329, #6332, #6333, #6334, #6335, #6336, #6339, #6345, #6348, #6351, #6353, #6356, #6357, #6360, #6361, #6369, #6370, #6371, #6377, #6378, #6379, #6381, #6382, #6383, #6387, #6388, #6390, #6391, #6392, #6393, #6394, #6397, #6398, #6399, #6403, #6409, #6410, #6418, #6419, #6422, #6423, #6424, #6425, #6431, #6432, #6433, #6434, #6437, #6439, #6443, #6444, #6445, #6446, #6447, #6448, #6449, #6450, #6451, #6455, #6456, #6457, #6458, #6462, #6463, #6466, #6467, #6468, #6469, #6472, #6475, #6478, #6480, #6481, #6482, #6485, #6486, #6487, #6488, #6489, #6490, #6491, #6496, #6498, #6501, #6505, #6509, #6511, #6513, #6514, #6515, #6519, #6521, #6522, #6523, #6526, #6527, #6528 | condizione ridondante × 166; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=LANES, soglia 1 | #6218 `LANES <- (CLEAR-G<=12, ERECTED<=9, LENGTH<=70, LOCATION<=6) [RHS<=1]` | #6428 | condizione ridondante × 1 |
| RHS=LANES, soglia 1 | #6220 `LANES <- (CLEAR-G<=12, ERECTED<=4, LENGTH<=70, LOCATION<=10) [RHS<=1]` | #6298, #6435, #6492, #6494 | condizione ridondante × 4 |
| RHS=LANES, soglia 1 | #6221 `LANES <- (CLEAR-G<=12, ERECTED<=5, LENGTH<=30, LOCATION<=12) [RHS<=1]` | #6493 | condizione ridondante × 1 |
| RHS=LANES, soglia 1 | #6406 `LANES <- (CLEAR-G<=12, ID<=1, LENGTH<=70, LOCATION<=4, T-OR-D<=12) [RHS<=1]` | #6355, #6426, #6427 | condizione ridondante × 3 |
| RHS=LANES, soglia 0 | #6543 `LANES <- (ERECTED<=6, LENGTH<=20, SPAN<=5) [RHS<=0]` | #6532, #6533, #6538, #6539, #6540, #6541, #6542, #6546, #6549, #6550, #6551, #6552, #6553, #6554, #6555, #6556, #6559, #6563, #6567, #6568, #6569, #6571, #6572, #6573, #6574, #6575, #6577, #6578, #6580, #6581, #6583, #6584, #6585, #6586, #6591, #6592, #6594, #6601, #6608, #6611, #6612, #6620, #6624, #6625, #6641, #6642, #6643, #6644, #6645, #6646, #6647, #6649, #6651, #6653, #6654, #6655, #6656, #6657, #6658, #6659, #6660, #6661, #6662, #6670, #6671, #6672, #6673, #6674, #6681, #6682, #6684, #6689, #6690, #6691, #6698, #6706, #6707, #6708, #6709, #6716, #6717, #6718, #6719, #6720, #6721, #6722, #6723, #6731, #6739, #6740, #6742, #6743, #6745, #6746, #6747, #6751, #6758, #6759, #6760, #6761, #6762, #6763, #6764, #6765, #6766, #6767, #6768, #6769, #6770, #6771, #6784, #6786, #6789, #6801, #6806, #6808, #6809, #6810, #6811, #6812, #6813, #6814, #6815, #6816, #6817, #6818, #6820, #6821, #6822, #6825, #6831, #6837, #6838, #6839, #6842, #6846, #6847, #6848, #6849, #6850, #6851, #6852, #6853, #6854, #6855, #6856, #6857, #6860, #6861, #6862, #6863, #6864, #6865, #6866, #6871, #6873, #6874, #6875, #6878, #6879, #6881, #6882, #6883, #6885, #6886, #6887, #6888, #6894, #6895, #6896, #6898, #6902, #6904, #6905, #6906, #6907, #6908, #6909, #6910, #6913, #6914, #6932, #6933, #6934, #6935, #6936, #6941, #6942, #6943, #6944, #6945, #6947, #6948, #6955, #6958, #6961, #6962, #6964, #6967, #6969, #6981, #6983, #6984, #6986, #6987, #6989, #6990, #6999, #7000, #7001, #7006, #7007, #7008, #7009, #7010, #7012, #7015, #7016, #7017, #7018, #7028, #7032, #7036, #7037, #7038, #7040, #7041, #7042, #7043, #7044, #7057, #7060, #7061, #7062, #7063, #7065, #7066, #7067, #7068, #7069, #7070, #7071, #7073, #7074, #7075, #7076, #7081, #7087, #7092, #7093, #7094, #7095, #7096, #7097, #7098, #7099, #7103, #7125, #7132, #7133, #7134, #7136, #7140, #7141, #7144, #7145, #7147, #7153, #7154, #7155, #7156, #7158, #7159, #7165, #7172, #7173, #7174, #7184, #7186, #7187, #7189, #7197, #7198, #7199, #7200, #7201, #7203, #7204, #7215, #7216, #7217, #7218, #7224, #7225, #7226, #7227, #7228, #7229, #7230, #7240, #7255, #7266, #7268, #7271, #7272, #7273, #7274, #7275, #7277, #7278, #7279, #7280, #7281, #7287, #7289, #7290, #7291, #7292, #7294, #7295, #7300, #7301, #7302, #7303, #7308, #7310, #7311, #7320, #7321, #7322, #7323, #7324, #7326, #7330, #7331, #7332, #7339, #7341, #7342, #7345, #7356, #7358, #7359, #7360, #7361, #7362, #7363, #7364, #7365, #7366, #7371, #7372, #7376, #7377, #7390, #7391, #7392, #7394, #7395, #7396, #7397, #7398, #7399, #7400, #7401, #7402, #7403, #7404, #7405, #7411, #7413, #7414, #7416, #7417, #7419, #7420, #7421, #7446, #7447, #7450, #7451, #7452, #7453, #7454, #7455, #7458, #7459, #7460, #7461, #7469, #7470, #7472, #7474, #7476, #7477, #7479, #7480, #7481, #7482, #7496, #7498, #7500, #7501, #7503, #7507, #7508, #7510, #7519, #7520, #7521, #7522, #7523, #7524, #7525, #7544, #7545, #7546, #7547, #7554, #7555, #7559, #7560, #7561, #7562, #7567, #7569, #7570, #7572, #7573, #7575, #7581, #7582, #7587, #7588, #7589, #7596, #7597, #7598, #7600, #7609, #7610, #7611, #7612, #7613, #7614, #7615, #7616, #7617, #7618, #7619, #7638, #7639, #7640, #7641, #7642, #7643, #7645, #7646, #7655, #7662, #7663, #7664, #7669, #7672, #7673, #7675, #7676, #7677, #7678, #7689, #7690, #7691, #7692, #7704, #7707, #7708, #7709, #7710, #7711, #7713, #7719, #7720, #7721, #7722, #7723, #7724, #7726, #7727, #7728 | condizione ridondante × 486; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #7317 `LANES <- (CLEAR-G<=12, ERECTED<=0, ID<=1, LOCATION<=7, TYPE<=6) [RHS<=0]` | #6535, #6582, #6613, #6614, #6639, #6640, #6835, #6903, #7114, #7232, #7262, #7408, #7418, #7462, #7577 | condizione ridondante × 15 |
| RHS=LANES, soglia 0 | #7169 `LANES <- (CLEAR-G<=12, ID<=1, LENGTH<=70, LOCATION<=4, PURPOSE<=7, T-OR-D<=12) [RHS<=0]` | #6560, #6609, #6970, #6971, #6972, #6973, #7064, #7166, #7167, #7168, #7288, #7299, #7314, #7315 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #7180 `LANES <- (CLEAR-G<=12, ERECTED<=9, LENGTH<=90, LOCATION<=6, TYPE<=5) [RHS<=0]` | #6570, #6597, #6598, #6669, #6712, #6975, #7181, #7182, #7183, #7235, #7236, #7237, #7238, #7239, #7243, #7244, #7245, #7344, #7373, #7410, #7412, #7415, #7438, #7439, #7440, #7441, #7487, #7599, #7602, #7703, #7705, #7706 | condizione ridondante × 25; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=LANES, soglia 0 | #6635 `LANES <- (CLEAR-G<=12, ERECTED<=7, ID<=1, LENGTH<=100, PURPOSE<=6, REL-L<=0, TYPE<=6) [RHS<=0]` | #6963 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #7122 `LANES <- (CLEAR-G<=12, ERECTED<=1, ID<=1, LENGTH<=70) [RHS<=0]` | #6636, #6663, #6728, #7123, #7267, #7312, #7313, #7456 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=LANES, soglia 0 | #6638 `LANES <- (CLEAR-G<=12, ID<=1, LOCATION<=1, PURPOSE<=6, REL-L<=1, SPAN<=12, T-OR-D<=12) [RHS<=0]` | #6696 | condizione ridondante × 1 |
| RHS=LANES, soglia 0 | #6724 `LANES <- (ERECTED<=5, LENGTH<=110, PURPOSE<=6, REL-L<=0, SPAN<=12, T-OR-D<=12, TYPE<=6) [RHS<=0]` | #7026 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=LANES, soglia 0 | #6755 `LANES <- (CLEAR-G<=12, ERECTED<=3, LENGTH<=30, LOCATION<=12) [RHS<=0]` | #6756, #6978, #7117 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=LANES, soglia 0 | #7150 `LANES <- (CLEAR-G<=12, ERECTED<=1, LOCATION<=12, MATERIAL<=4, REL-L<=0, SPAN<=5, T-OR-D<=12) [RHS<=0]` | #7004, #7383, #7531, #7532, #7534 | a parità di distanza, si tiene la prima nell'ordine del file × 4; condizione ridondante × 1 |
| RHS=CLEAR-G, soglia 0 | #8093 `CLEAR-G <- (ERECTED<=3, LENGTH<=70, TYPE<=5) [RHS<=0]` | #7733, #7742, #7761, #7762, #7768, #7794, #7795, #7800, #7816, #7825, #7829, #7857, #7877, #7880, #7910, #7917, #7918, #7919, #7920, #7927, #7928, #7944, #7954, #7955, #7972, #8096, #8098, #8110, #8128, #8136, #8146, #8153, #8167, #8168, #8169, #8170, #8171, #8201, #8203, #8204, #8205, #8206, #8268, #8278, #8280, #8281, #8297, #8344, #8346, #8353, #8370, #8371, #8372, #8402, #8422 | condizione ridondante × 53; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=CLEAR-G, soglia 0 | #7763 `CLEAR-G <- (ERECTED<=7, LENGTH<=50, RIVER<=1) [RHS<=0]` | #7734, #7743, #7746, #7756, #7764, #7765, #7766, #7767, #7776, #7781, #7784, #7785, #7786, #7788, #7798, #7826, #7835, #7846, #7866, #7870, #7871, #7873, #7874, #7891, #7913, #7915, #7916, #7923, #7939, #7940, #7945, #7966, #7970, #7984, #7985, #7986, #7987, #7996, #7997, #7999, #8001, #8005, #8006, #8015, #8018, #8019, #8022, #8023, #8028, #8032, #8034, #8042, #8051, #8052, #8053, #8069, #8115, #8120, #8123, #8125, #8129, #8138, #8148, #8159, #8161, #8173, #8186, #8192, #8194, #8196, #8197, #8198, #8210, #8213, #8214, #8215, #8242, #8255, #8257, #8258, #8260, #8277, #8279, #8284, #8286, #8287, #8294, #8296, #8304, #8305, #8306, #8307, #8308, #8348, #8364, #8365, #8367, #8394, #8418, #8419, #8420, #8429, #8432 | condizione ridondante × 98; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=CLEAR-G, soglia 0 | #7818 `CLEAR-G <- (ERECTED<=3, ID<=1, LANES<=1.2, LOCATION<=1) [RHS<=0]` | #7747, #7760, #7897, #8024, #8064, #8127, #8134, #8188, #8224, #8240, #8261, #8276, #8282, #8283, #8408 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=CLEAR-G, soglia 0 | #8431 `CLEAR-G <- (ERECTED<=11, LENGTH<=0) [RHS<=0]` | #7789, #7806, #7815, #7819, #7834, #7856, #7921, #7952, #8094, #8095, #8097, #8099, #8245, #8298, #8338, #8373, #8382, #8412 | condizione ridondante × 18 |
| RHS=CLEAR-G, soglia 0 | #7878 `CLEAR-G <- (LENGTH<=70, LOCATION<=7, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #7791, #7805, #7809, #7830, #7876, #7901, #7902, #7908, #7912, #7932, #7934, #7936, #7953, #7981, #8003, #8011, #8041, #8088, #8089, #8100, #8178, #8180, #8220, #8223, #8232, #8233, #8256, #8262, #8264, #8288, #8299, #8311, #8327, #8328, #8335, #8356, #8398, #8399 | condizione ridondante × 35; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=CLEAR-G, soglia 0 | #8337 `CLEAR-G <- (ERECTED<=11, LENGTH<=10, REL-L<=1) [RHS<=0]` | #7828, #7924, #8345, #8401, #8413 | condizione ridondante × 5 |
| RHS=CLEAR-G, soglia 0 | #7894 `CLEAR-G <- (LENGTH<=70, MATERIAL<=4, SPAN<=5, T-OR-D<=12, TYPE<=5) [RHS<=0]` | #7895 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=CLEAR-G, soglia 0 | #7938 `CLEAR-G <- (LENGTH<=40, MATERIAL<=2, RIVER<=11, SPAN<=5, T-OR-D<=12) [RHS<=0]` | #8383, #8384 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #7958 `CLEAR-G <- (LANES<=1.2, LOCATION<=1, REL-L<=0, TYPE<=3) [RHS<=0]` | #7976, #8374 | condizione ridondante × 2 |
| RHS=CLEAR-G, soglia 0 | #7965 `CLEAR-G <- (LENGTH<=40, MATERIAL<=4, PURPOSE<=6, RIVER<=11, T-OR-D<=12) [RHS<=0]` | #7962, #7963, #8025 | condizione ridondante × 3 |
| RHS=T-OR-D, soglia 0 | #8739 `T-OR-D <- (LANES<=1.2, LENGTH<=70, SPAN<=5, TYPE<=5) [RHS<=0]` | #8433, #8483, #8484, #8486, #8487, #8501, #8502, #8509, #8510, #8523, #8529, #8583, #8584, #8585, #8650, #8651, #8652, #8657, #8678, #8679, #8681, #8694, #8709, #8720, #8721, #8743, #8749, #8767, #8768, #8769, #8770, #8804, #8805, #8806, #8826, #8827, #8860, #8880, #8881, #8882, #8890, #8902, #8903, #8918, #8921, #8929, #8943, #8944, #8969, #8970, #8971, #8982, #9001, #9014, #9074, #9075, #9085, #9099 | condizione ridondante × 51; a parità di distanza, si tiene la prima nell'ordine del file × 7 |
| RHS=T-OR-D, soglia 0 | #8476 `T-OR-D <- (ERECTED<=3, LANES<=1.2, PURPOSE<=6, SPAN<=5, TYPE<=4) [RHS<=0]` | #8478, #8539, #8624, #8658, #8659, #8683, #8777, #8831, #8861, #8894, #8964, #9050, #9076 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=T-OR-D, soglia 0 | #8641 `T-OR-D <- (ERECTED<=12, LANES<=1.2, LENGTH<=120, REL-L<=0) [RHS<=0]` | #8553, #8602, #8643, #8733, #8819, #8856, #8966, #8967, #8974, #8980, #9094 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=T-OR-D, soglia 0 | #8561 `T-OR-D <- (CLEAR-G<=12, ERECTED<=4, LOCATION<=4, PURPOSE<=6, REL-L<=0, TYPE<=5) [RHS<=0]` | #9057 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8593 `T-OR-D <- (CLEAR-G<=12, ID<=1, LENGTH<=40, REL-L<=1, RIVER<=12) [RHS<=0]` | #8723 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=T-OR-D, soglia 0 | #8991 `T-OR-D <- (LENGTH<=40, REL-L<=1, RIVER<=12, TYPE<=4) [RHS<=0]` | #8656, #8828 | condizione ridondante × 2 |
| RHS=T-OR-D, soglia 0 | #8920 `T-OR-D <- (LANES<=1.2, LENGTH<=120, REL-L<=1, TYPE<=4) [RHS<=0]` | #8682, #8708, #8889, #8914 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 5 | #9107 `MATERIAL <- (T-OR-D<=12) [RHS<=5]` | #9108, #9111 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 5 | #9113 `MATERIAL <- (ID<=1, LOCATION<=3, REL-L<=0) [RHS<=5]` | #9114 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9133 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=1) [RHS<=3]` | #9124, #9125, #9129, #9139, #9141, #9151, #9155, #9159, #9172, #9176, #9206, #9208, #9217, #9219, #9227, #9231, #9273, #9274, #9275, #9305, #9306, #9323, #9345, #9346, #9347, #9351, #9375, #9398, #9407, #9414, #9415, #9418, #9432, #9433, #9471, #9485, #9505, #9511, #9530, #9531 | condizione ridondante × 40 |
| RHS=MATERIAL, soglia 3 | #9539 `MATERIAL <- (ERECTED<=12, LENGTH<=0) [RHS<=3]` | #9128, #9134, #9232, #9256, #9257, #9263, #9280, #9312, #9341, #9343, #9458, #9486, #9488, #9489 | condizione ridondante × 14 |
| RHS=MATERIAL, soglia 3 | #9132 `MATERIAL <- (CLEAR-G<=12, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=6) [RHS<=3]` | #9146, #9198, #9224, #9302, #9337, #9364, #9365, #9507, #9508, #9509 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 3 | #9142 `MATERIAL <- (LENGTH<=20, RIVER<=11, SPAN<=3, T-OR-D<=12, TYPE<=7) [RHS<=3]` | #9348, #9408, #9481 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9149 `MATERIAL <- (CLEAR-G<=12, ID<=1, LENGTH<=70, PURPOSE<=6) [RHS<=3]` | #9154, #9168, #9196, #9225, #9268, #9292, #9316, #9322, #9374, #9394, #9428, #9448, #9503 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9269 `MATERIAL <- (LANES<=1.2, LENGTH<=120, PURPOSE<=6, REL-L<=0, RIVER<=11) [RHS<=3]` | #9150, #9171, #9226, #9261, #9326, #9367, #9368, #9369, #9370, #9372, #9421, #9445, #9461, #9501, #9518, #9519 | condizione ridondante × 11; a parità di distanza, si tiene la prima nell'ordine del file × 5 |
| RHS=MATERIAL, soglia 3 | #9310 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=6, SPAN<=3) [RHS<=3]` | #9177, #9222, #9241, #9290, #9355, #9384, #9424, #9443, #9500 | condizione ridondante × 9 |
| RHS=MATERIAL, soglia 3 | #9295 `MATERIAL <- (CLEAR-G<=12, ID<=1, LENGTH<=30) [RHS<=3]` | #9178, #9449 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #9201 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, REL-L<=0, SPAN<=5) [RHS<=3]` | #9239, #9240, #9253, #9276, #9371, #9389, #9411, #9437, #9438, #9473, #9495, #9496 | condizione ridondante × 12 |
| RHS=MATERIAL, soglia 3 | #9259 `MATERIAL <- (ID<=1, LOCATION<=1, PURPOSE<=6, REL-L<=0) [RHS<=3]` | #9210, #9245, #9327, #9366, #9490 | condizione ridondante × 5 |
| RHS=MATERIAL, soglia 3 | #9406 `MATERIAL <- (CLEAR-G<=12, LENGTH<=110, PURPOSE<=6, RIVER<=11, SPAN<=3) [RHS<=3]` | #9220 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 3 | #9228 `MATERIAL <- (CLEAR-G<=12, LENGTH<=30, PURPOSE<=6, TYPE<=7) [RHS<=3]` | #9336, #9493 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #9296 `MATERIAL <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=120) [RHS<=3]` | #9237, #9423, #9425 | condizione ridondante × 3 |
| RHS=MATERIAL, soglia 3 | #9311 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=2, SPAN<=5) [RHS<=3]` | #9357, #9393, #9427, #9447, #9502, #9506 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 3 | #9416 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=6, SPAN<=5, TYPE<=7) [RHS<=3]` | #9442, #9475 | condizione ridondante × 2 |
| RHS=MATERIAL, soglia 3 | #9459 `MATERIAL <- (CLEAR-G<=12, LENGTH<=30, PURPOSE<=6, SPAN<=5) [RHS<=3]` | #9492 | condizione ridondante × 1 |
| RHS=MATERIAL, soglia 0 | #9617 `MATERIAL <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=1, TYPE<=5) [RHS<=0]` | #9547, #9586, #9622, #9624, #9626, #9627, #9667, #9668, #9672, #9716, #9730, #9768, #9783, #9799, #9817, #9852, #9855, #9862, #9863, #9876, #9877, #9911, #9940, #9961, #10035, #10037, #10066, #10067, #10089, #10141, #10143, #10189, #10208, #10266, #10275 | condizione ridondante × 34; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9551 `MATERIAL <- (ERECTED<=0, REL-L<=0, SPAN<=5) [RHS<=0]` | #9699, #9830, #9988, #10206, #10307 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=MATERIAL, soglia 0 | #9553 `MATERIAL <- (ID<=1, LENGTH<=110, PURPOSE<=6, TYPE<=3) [RHS<=0]` | #9612, #9621, #9625, #9670, #9811, #9816, #9843, #9844, #9930, #10161, #10162, #10165 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #9563 `MATERIAL <- (CLEAR-G<=12, LOCATION<=1, PURPOSE<=5, REL-L<=0, TYPE<=5) [RHS<=0]` | #9610, #9700, #9715, #9938, #9939, #10027, #10072, #10269, #10270 | condizione ridondante × 8; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9937 `MATERIAL <- (LENGTH<=20, RIVER<=11, SPAN<=3, TYPE<=4) [RHS<=0]` | #9570, #9571, #9592, #9927, #10019, #10132, #10145, #10198, #10218, #10291 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=MATERIAL, soglia 0 | #9651 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #9611, #9637, #9724, #9775, #9776, #9782, #9819, #9902, #9969, #10017, #10117, #10247, #10249 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #9725 `MATERIAL <- (LENGTH<=70, LOCATION<=7, PURPOSE<=6, REL-L<=0) [RHS<=0]` | #9614, #9656, #9711, #9712, #9750, #9751, #9757, #9764, #9765, #9788, #9790, #9792, #9835, #9850, #9856, #9858, #9879, #9925, #9926, #9964, #9965, #9966, #9968, #9973, #9974, #10046, #10047, #10049, #10050, #10063, #10064, #10065, #10129, #10130, #10131, #10167, #10190, #10199, #10213, #10254, #10255, #10263, #10265, #10282, #10283, #10284, #10285 | condizione ridondante × 47 |
| RHS=MATERIAL, soglia 0 | #9671 `MATERIAL <- (ID<=1, LENGTH<=110, LOCATION<=12, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #9717, #9791, #9845, #9931, #10083, #10134, #10181, #10250, #10300 | a parità di distanza, si tiene la prima nell'ordine del file × 6; condizione ridondante × 3 |
| RHS=MATERIAL, soglia 0 | #9728 `MATERIAL <- (CLEAR-G<=12, LENGTH<=20, LOCATION<=12, PURPOSE<=7, SPAN<=5) [RHS<=0]` | #9989, #10268 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=MATERIAL, soglia 0 | #10299 `MATERIAL <- (CLEAR-G<=12, LENGTH<=20, TYPE<=5) [RHS<=0]` | #9753, #9754, #9928, #10069 | condizione ridondante × 4 |
| RHS=MATERIAL, soglia 0 | #9787 `MATERIAL <- (LANES<=0.9, LENGTH<=80, LOCATION<=12, REL-L<=0, TYPE<=7) [RHS<=0]` | #9859, #10010, #10045, #10061, #10133, #10144, #10154, #10248, #10253, #10264 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 4 |
| RHS=MATERIAL, soglia 0 | #10009 `MATERIAL <- (CLEAR-G<=12, LENGTH<=70, PURPOSE<=6, REL-L<=12, TYPE<=5) [RHS<=0]` | #10013 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #10119 `MATERIAL <- (CLEAR-G<=12, LENGTH<=20, PURPOSE<=7, RIVER<=11, SPAN<=5) [RHS<=0]` | #10246 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=MATERIAL, soglia 0 | #10138 `MATERIAL <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=120, LOCATION<=4, TYPE<=5) [RHS<=0]` | #10214, #10294 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10365 `SPAN <- (ERECTED<=0, RIVER<=11) [RHS<=6]` | #10323, #10341, #10449 | condizione ridondante × 3 |
| RHS=SPAN, soglia 6 | #10326 `SPAN <- (ID<=1, LENGTH<=50, PURPOSE<=6) [RHS<=6]` | #10456, #10478 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #10327 `SPAN <- (ID<=1, LENGTH<=120, PURPOSE<=6, TYPE<=7) [RHS<=6]` | #10373, #10444 | sbilanciata × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10519 `SPAN <- (LENGTH<=20, PURPOSE<=6) [RHS<=6]` | #10330 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #10443 `SPAN <- (CLEAR-G<=12, ERECTED<=0, LOCATION<=12) [RHS<=6]` | #10332, #10382, #10383, #10392, #10448, #10483 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10334 `SPAN <- (CLEAR-G<=12, LENGTH<=40, PURPOSE<=6) [RHS<=6]` | #10353 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10524 `SPAN <- (ERECTED<=9, LENGTH<=80) [RHS<=6]` | #10337, #10356 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #10350 `SPAN <- (ERECTED<=4, LANES<=1.2, LOCATION<=7, PURPOSE<=6, RIVER<=11, T-OR-D<=12) [RHS<=6]` | #10372 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10388 `SPAN <- (ERECTED<=12, LENGTH<=120, PURPOSE<=6, TYPE<=5) [RHS<=6]` | #10351, #10437 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10522 `SPAN <- (ERECTED<=1, LENGTH<=120) [RHS<=6]` | #10355 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #10357 `SPAN <- (LENGTH<=40, PURPOSE<=6, TYPE<=5) [RHS<=6]` | #10375, #10517 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10402 `SPAN <- (ID<=1, LANES<=1.2, LOCATION<=1, MATERIAL<=2, PURPOSE<=6) [RHS<=6]` | #10363, #10370, #10421, #10465 | condizione ridondante × 4 |
| RHS=SPAN, soglia 6 | #10364 `SPAN <- (ERECTED<=12, LENGTH<=120, LOCATION<=12, PURPOSE<=6) [RHS<=6]` | #10389, #10500 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #10518 `SPAN <- (LENGTH<=120, LOCATION<=3, PURPOSE<=6) [RHS<=6]` | #10374, #10411 | condizione ridondante × 2 |
| RHS=SPAN, soglia 6 | #10381 `SPAN <- (CLEAR-G<=12, LOCATION<=0, PURPOSE<=5, T-OR-D<=12, TYPE<=7) [RHS<=6]` | #10425 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10390 `SPAN <- (LENGTH<=40, REL-L<=0, T-OR-D<=12) [RHS<=6]` | #10504 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10391 `SPAN <- (ID<=1, LENGTH<=90, RIVER<=12, T-OR-D<=12) [RHS<=6]` | #10467 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10428 `SPAN <- (LENGTH<=20, LOCATION<=2) [RHS<=6]` | #10525 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 6 | #10441 `SPAN <- (ERECTED<=12, LANES<=1.2, LOCATION<=1, PURPOSE<=6, TYPE<=7) [RHS<=6]` | #10460 | condizione ridondante × 1 |
| RHS=SPAN, soglia 6 | #10481 `SPAN <- (LENGTH<=120, LOCATION<=2, RIVER<=12) [RHS<=6]` | #10512 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 4 | #10530 `SPAN <- (ERECTED<=1, ID<=1, LENGTH<=70) [RHS<=4]` | #10529 | condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #10850 `SPAN <- (ERECTED<=2, LANES<=1.2, LENGTH<=80) [RHS<=0]` | #10579, #10592, #10654, #10669, #10734, #10852 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #10585 `SPAN <- (CLEAR-G<=12, ID<=1, LENGTH<=120, LOCATION<=1, PURPOSE<=7) [RHS<=0]` | #10677, #10822 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #10636 `SPAN <- (ERECTED<=12, LENGTH<=120, LOCATION<=1, TYPE<=5) [RHS<=0]` | #10591, #10609, #10610, #10707, #10711, #10742, #10753, #10778, #10814, #10863, #10913, #10915 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 0 | #10601 `SPAN <- (ID<=1, LOCATION<=0, PURPOSE<=7, T-OR-D<=12, TYPE<=7) [RHS<=0]` | #10639 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=SPAN, soglia 0 | #10683 `SPAN <- (ID<=1, LANES<=1.2, LOCATION<=1, PURPOSE<=6, TYPE<=5) [RHS<=0]` | #10607, #10700, #10848 | condizione ridondante × 3 |
| RHS=SPAN, soglia 0 | #10622 `SPAN <- (ERECTED<=2, ID<=1, LENGTH<=90, TYPE<=5) [RHS<=0]` | #10608, #10624, #10774, #10775, #10923 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=SPAN, soglia 0 | #10708 `SPAN <- (ERECTED<=12, LENGTH<=110, LOCATION<=1, MATERIAL<=2) [RHS<=0]` | #10645, #10648, #10652, #10741, #10777, #10779, #10832, #10864, #10874, #10914 | condizione ridondante × 7; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=SPAN, soglia 0 | #10676 `SPAN <- (ERECTED<=0, ID<=1, LOCATION<=12, T-OR-D<=12) [RHS<=0]` | #10819, #10902 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=SPAN, soglia 0 | #10679 `SPAN <- (CLEAR-G<=12, ERECTED<=0, LENGTH<=120) [RHS<=0]` | #10816, #10851, #10907, #10917 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=SPAN, soglia 0 | #10732 `SPAN <- (ID<=1, LOCATION<=0, MATERIAL<=2, PURPOSE<=5) [RHS<=0]` | #10933, #10934, #10935 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #10946 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=0, PURPOSE<=6) [RHS<=2]` | #11137, #11148 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #10948 `REL-L <- (LENGTH<=60, LOCATION<=12, MATERIAL<=4, TYPE<=6) [RHS<=2]` | #11043 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10960 `REL-L <- (LENGTH<=40, LOCATION<=6, TYPE<=5) [RHS<=2]` | #10949, #10955, #10967, #10969, #10970, #10972, #11002, #11021, #11071, #11080, #11090, #11091, #11092, #11100, #11111, #11147, #11167, #11183, #11239 | condizione ridondante × 13; a parità di distanza, si tiene la prima nell'ordine del file × 6 |
| RHS=REL-L, soglia 2 | #10950 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=12, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11181 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10951 `REL-L <- (ERECTED<=7, ID<=1, PURPOSE<=6, RIVER<=11, T-OR-D<=12) [RHS<=2]` | #10981 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10993 `REL-L <- (ERECTED<=12, LOCATION<=3, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #10953, #11135 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #11156 `REL-L <- (ERECTED<=0, TYPE<=4) [RHS<=2]` | #10954, #10991, #11011, #11014, #11022, #11046, #11047, #11076, #11097, #11204 | condizione ridondante × 9; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10959 `REL-L <- (LENGTH<=30, LOCATION<=12, TYPE<=5) [RHS<=2]` | #11055, #11069, #11108, #11134, #11232 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #10961 `REL-L <- (LENGTH<=40, LOCATION<=12, TYPE<=4) [RHS<=2]` | #11010, #11035, #11149, #11178, #11241 | condizione ridondante × 5 |
| RHS=REL-L, soglia 2 | #10963 `REL-L <- (CLEAR-G<=12, LENGTH<=60, LOCATION<=6) [RHS<=2]` | #10965, #11113 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #10966 `REL-L <- (CLEAR-G<=12, ERECTED<=12, LENGTH<=70, RIVER<=11) [RHS<=2]` | #11050, #11077, #11220 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 2 | #10968 `REL-L <- (ERECTED<=12, LENGTH<=0, RIVER<=11) [RHS<=2]` | #11089, #11144, #11219 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10976 `REL-L <- (LENGTH<=70, MATERIAL<=4, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #10973, #11044 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #11129 `REL-L <- (LENGTH<=20, PURPOSE<=6, T-OR-D<=12) [RHS<=2]` | #10974, #11056, #11057, #11117 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #11058 `REL-L <- (LENGTH<=110, MATERIAL<=4, TYPE<=4) [RHS<=2]` | #10977, #11040 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #11094 `REL-L <- (ERECTED<=12, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #10979, #11005, #11124 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #10980 `REL-L <- (ERECTED<=12, LENGTH<=70, PURPOSE<=7, RIVER<=11) [RHS<=2]` | #11013, #11082, #11145, #11176 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11000 `REL-L <- (LANES<=0.9, LENGTH<=20, MATERIAL<=2) [RHS<=2]` | #10983, #11036, #11107, #11208 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11138 `REL-L <- (ERECTED<=12, RIVER<=11, SPAN<=12, TYPE<=4) [RHS<=2]` | #10984, #11079 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #10994 `REL-L <- (ERECTED<=8, LOCATION<=12, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #10987, #11173, #11222 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #11214 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=12, SPAN<=12) [RHS<=2]` | #10988, #10992, #11019, #11116, #11203 | condizione ridondante × 5 |
| RHS=REL-L, soglia 2 | #10995 `REL-L <- (LENGTH<=20, PURPOSE<=7, RIVER<=11, T-OR-D<=12, TYPE<=7) [RHS<=2]` | #10996, #11072 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 2 | #11031 `REL-L <- (CLEAR-G<=12, LENGTH<=70, LOCATION<=6, PURPOSE<=6) [RHS<=2]` | #10997 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11206 `REL-L <- (ID<=1, LENGTH<=70, MATERIAL<=4, PURPOSE<=6) [RHS<=2]` | #10998 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11003 `REL-L <- (ERECTED<=7, ID<=1, RIVER<=11, SPAN<=12, TYPE<=7) [RHS<=2]` | #11023, #11074 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11008 `REL-L <- (ERECTED<=0, ID<=1, TYPE<=5) [RHS<=2]` | #11009, #11024, #11048, #11199, #11231 | a parità di distanza, si tiene la prima nell'ordine del file × 3; condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #11120 `REL-L <- (LANES<=1.2, LENGTH<=30, PURPOSE<=6) [RHS<=2]` | #11015, #11102, #11240 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #11243 `REL-L <- (ERECTED<=2, LENGTH<=60) [RHS<=2]` | #11017, #11083, #11110, #11125, #11163, #11198 | condizione ridondante × 6 |
| RHS=REL-L, soglia 2 | #11038 `REL-L <- (CLEAR-G<=12, LENGTH<=70, RIVER<=11, T-OR-D<=12) [RHS<=2]` | #11201 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11041 `REL-L <- (CLEAR-G<=12, LENGTH<=10, PURPOSE<=7, TYPE<=7) [RHS<=2]` | #11042 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11141 `REL-L <- (LENGTH<=70, LOCATION<=4, MATERIAL<=4) [RHS<=2]` | #11051, #11052, #11115, #11185 | condizione ridondante × 4 |
| RHS=REL-L, soglia 2 | #11053 `REL-L <- (ID<=1, LENGTH<=120, LOCATION<=12, MATERIAL<=4) [RHS<=2]` | #11158 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11063 `REL-L <- (ERECTED<=6, ID<=1, LOCATION<=7, T-OR-D<=12) [RHS<=2]` | #11175 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11127 `REL-L <- (CLEAR-G<=12, ID<=1, LENGTH<=110, LOCATION<=12) [RHS<=2]` | #11065 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11130 `REL-L <- (CLEAR-G<=12, LENGTH<=10, SPAN<=5, TYPE<=7) [RHS<=2]` | #11067, #11131 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11068 `REL-L <- (ID<=1, LENGTH<=120, TYPE<=4) [RHS<=2]` | #11151, #11196 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #11157 `REL-L <- (ERECTED<=8, RIVER<=11, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11075, #11087 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #11081 `REL-L <- (ERECTED<=7, ID<=1, LENGTH<=120, RIVER<=11) [RHS<=2]` | #11093, #11142, #11184, #11209 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11242 `REL-L <- (ERECTED<=0, LENGTH<=70) [RHS<=2]` | #11095, #11146, #11217 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #11105 `REL-L <- (ERECTED<=5, MATERIAL<=4, PURPOSE<=6, RIVER<=11, SPAN<=12) [RHS<=2]` | #11227 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11106 `REL-L <- (ERECTED<=7, ID<=1, LOCATION<=12, PURPOSE<=6, SPAN<=12) [RHS<=2]` | #11189 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11109 `REL-L <- (CLEAR-G<=12, LANES<=1.2, RIVER<=11, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11179 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11112 `REL-L <- (CLEAR-G<=12, LENGTH<=20, SPAN<=5, T-OR-D<=12, TYPE<=7) [RHS<=2]` | #11200 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11133 `REL-L <- (LENGTH<=20, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #11132, #11152, #11225 | condizione ridondante × 2; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11140 `REL-L <- (LENGTH<=30, LOCATION<=12, MATERIAL<=4) [RHS<=2]` | #11237 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11224 `REL-L <- (ERECTED<=3, LENGTH<=60, MATERIAL<=2) [RHS<=2]` | #11154, #11155, #11169 | condizione ridondante × 3 |
| RHS=REL-L, soglia 2 | #11205 `REL-L <- (ERECTED<=0, LOCATION<=4) [RHS<=2]` | #11160, #11164, #11192, #11193, #11228, #11229 | condizione ridondante × 6 |
| RHS=REL-L, soglia 2 | #11210 `REL-L <- (ERECTED<=8, PURPOSE<=6, RIVER<=11, T-OR-D<=12, TYPE<=4) [RHS<=2]` | #11166 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11172 `REL-L <- (CLEAR-G<=12, LANES<=0.9, LENGTH<=20, TYPE<=7) [RHS<=2]` | #11236 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11188 `REL-L <- (ERECTED<=12, LOCATION<=12, SPAN<=12, TYPE<=4) [RHS<=2]` | #11174, #11180 | condizione ridondante × 2 |
| RHS=REL-L, soglia 2 | #11177 `REL-L <- (LENGTH<=70, LOCATION<=12, MATERIAL<=4, RIVER<=11) [RHS<=2]` | #11194 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11186 `REL-L <- (ID<=2, LENGTH<=30, PURPOSE<=6, RIVER<=11) [RHS<=2]` | #11207 | a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 2 | #11235 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LENGTH<=70, PURPOSE<=6, TYPE<=5) [RHS<=2]` | #11197 | condizione ridondante × 1 |
| RHS=REL-L, soglia 2 | #11202 `REL-L <- (CLEAR-G<=12, ID<=1, LENGTH<=110, RIVER<=11) [RHS<=2]` | #11230 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #11247 `REL-L <- (CLEAR-G<=12, LANES<=1.2, LOCATION<=0, T-OR-D<=12, TYPE<=5) [RHS<=1]` | #11405, #11608 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #11667 `REL-L <- (ERECTED<=0, LOCATION<=1) [RHS<=1]` | #11248, #11264, #11272, #11273, #11274, #11275, #11276, #11277, #11278, #11285, #11287, #11288, #11290, #11291, #11305, #11306, #11317, #11322, #11329, #11336, #11359, #11360, #11361, #11362, #11381, #11382, #11388, #11396, #11397, #11406, #11410, #11411, #11414, #11415, #11424, #11435, #11436, #11438, #11443, #11449, #11454, #11458, #11479, #11483, #11484, #11487, #11491, #11521, #11522, #11523, #11524, #11542, #11544, #11556, #11566, #11567, #11587, #11588, #11618, #11619, #11620, #11629, #11631, #11641, #11642, #11645, #11648, #11650, #11651, #11652, #11653, #11659, #11660, #11661, #11662, #11672, #11677 | condizione ridondante × 77 |
| RHS=REL-L, soglia 1 | #11335 `REL-L <- (ERECTED<=0, LANES<=1.2, PURPOSE<=6, T-OR-D<=12, TYPE<=5) [RHS<=1]` | #11249, #11408, #11409, #11492, #11697 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #11348 `REL-L <- (ERECTED<=3, ID<=1, LENGTH<=60, TYPE<=5) [RHS<=1]` | #11252, #11266, #11268, #11297, #11298, #11299, #11300, #11301, #11302, #11303, #11326, #11327, #11328, #11351, #11352, #11353, #11354, #11355, #11356, #11357, #11373, #11374, #11375, #11376, #11386, #11393, #11395, #11428, #11451, #11452, #11453, #11467, #11468, #11474, #11475, #11496, #11502, #11503, #11508, #11509, #11510, #11515, #11517, #11535, #11546, #11547, #11548, #11552, #11553, #11557, #11558, #11559, #11560, #11561, #11562, #11573, #11576, #11586, #11591, #11600, #11601, #11602, #11616, #11617, #11621, #11622, #11623, #11624, #11625, #11626, #11628, #11634, #11635, #11636, #11649, #11663, #11664, #11684, #11685, #11715, #11716 | condizione ridondante × 63; a parità di distanza, si tiene la prima nell'ordine del file × 18 |
| RHS=REL-L, soglia 1 | #11263 `REL-L <- (ERECTED<=9, ID<=1, LENGTH<=120, PURPOSE<=6, TYPE<=5) [RHS<=1]` | #11401, #11538 | a parità di distanza, si tiene la prima nell'ordine del file × 1; condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #11346 `REL-L <- (ERECTED<=12, ID<=1, LENGTH<=120, TYPE<=4) [RHS<=1]` | #11265, #11269, #11270, #11332, #11390, #11633, #11686 | condizione ridondante × 7 |
| RHS=REL-L, soglia 1 | #11384 `REL-L <- (CLEAR-G<=12, LENGTH<=20, PURPOSE<=6, TYPE<=4) [RHS<=1]` | #11281 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #11321 `REL-L <- (ERECTED<=0, ID<=1, T-OR-D<=12, TYPE<=5) [RHS<=1]` | #11286 | condizione ridondante × 1 |
| RHS=REL-L, soglia 1 | #11568 `REL-L <- (CLEAR-G<=12, ERECTED<=0, RIVER<=1, TYPE<=4) [RHS<=1]` | #11289, #11316, #11385, #11391, #11412, #11413, #11434, #11437, #11444, #11463, #11480, #11485, #11486, #11488, #11597, #11654, #11655, #11656, #11657, #11658, #11675, #11687 | condizione ridondante × 21; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11292 `REL-L <- (CLEAR-G<=12, LENGTH<=10, LOCATION<=12, TYPE<=4) [RHS<=1]` | #11293, #11416, #11647, #11679, #11680, #11698, #11699 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #11640 `REL-L <- (ERECTED<=0, LOCATION<=3, TYPE<=6) [RHS<=1]` | #11307, #11594, #11630, #11676, #11702 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11312 `REL-L <- (CLEAR-G<=12, LENGTH<=60, LOCATION<=3, PURPOSE<=6, TYPE<=5) [RHS<=1]` | #11313, #11314, #11330, #11331, #11439, #11440, #11669 | condizione ridondante × 5; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 1 | #11318 `REL-L <- (CLEAR-G<=12, ERECTED<=12, ID<=1, PURPOSE<=5, RIVER<=11, T-OR-D<=12, TYPE<=4) [RHS<=1]` | #11319, #11578, #11579 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 1 | #11343 `REL-L <- (ERECTED<=1, ID<=1, LENGTH<=60, TYPE<=6) [RHS<=1]` | #11377, #11392, #11394, #11427, #11441, #11470, #11494, #11497, #11514, #11516, #11519, #11536, #11683 | condizione ridondante × 12; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11543 `REL-L <- (ERECTED<=12, ID<=1, PURPOSE<=6, RIVER<=11, SPAN<=5, TYPE<=4) [RHS<=1]` | #11425, #11545 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11465 `REL-L <- (ERECTED<=0, LANES<=1.2, LOCATION<=2) [RHS<=1]` | #11457, #11589 | condizione ridondante × 2 |
| RHS=REL-L, soglia 1 | #11582 `REL-L <- (CLEAR-G<=12, ERECTED<=0, ID<=1, LANES<=1.2, TYPE<=5) [RHS<=1]` | #11472, #11609 | condizione ridondante × 1; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 1 | #11501 `REL-L <- (ERECTED<=0, LENGTH<=70, TYPE<=6) [RHS<=1]` | #11511, #11534 | a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #11973 `REL-L <- (ID<=1, LENGTH<=120, PURPOSE<=6, RIVER<=12, TYPE<=3) [RHS<=0]` | #11717, #11809, #11810, #11812, #11896, #11955, #11956, #11974, #12019, #12089, #12224, #12344 | condizione ridondante × 10; a parità di distanza, si tiene la prima nell'ordine del file × 2 |
| RHS=REL-L, soglia 0 | #12429 `REL-L <- (ERECTED<=0, LOCATION<=1, PURPOSE<=6) [RHS<=0]` | #11722, #11749, #11763, #11764, #11765, #11771, #11844, #11979, #11980, #11989, #12002, #12005, #12056, #12070, #12071, #12077, #12078, #12079, #12122, #12136, #12140, #12141, #12150, #12151, #12152, #12153, #12186, #12187, #12190, #12220, #12276, #12277, #12278, #12323, #12324, #12339, #12349, #12365, #12366, #12404, #12405, #12410, #12417, #12418, #12419, #12420, #12421, #12422, #12423, #12431, #12464, #12465, #12484, #12485, #12486, #12487, #12525, #12526 | condizione ridondante × 58 |
| RHS=REL-L, soglia 0 | #11865 `REL-L <- (ERECTED<=1, ID<=1, LENGTH<=120, TYPE<=4) [RHS<=0]` | #11728, #11773, #11775, #11793, #11794, #11796, #11800, #11801, #11803, #11815, #11817, #11831, #11833, #11834, #11835, #11836, #11837, #11839, #11840, #11841, #11842, #11846, #11847, #11848, #11855, #11859, #11867, #11868, #11869, #11871, #11872, #11873, #11874, #11879, #11880, #11881, #11882, #11885, #11888, #11893, #11900, #11901, #11902, #11903, #11914, #11916, #11937, #11939, #11940, #11941, #11942, #11943, #11944, #11945, #11965, #11996, #12006, #12007, #12008, #12009, #12021, #12035, #12037, #12057, #12059, #12060, #12065, #12100, #12101, #12102, #12109, #12111, #12112, #12114, #12133, #12134, #12135, #12139, #12158, #12159, #12160, #12161, #12162, #12165, #12172, #12177, #12181, #12191, #12215, #12217, #12218, #12219, #12240, #12242, #12243, #12249, #12250, #12251, #12252, #12259, #12268, #12290, #12298, #12312, #12315, #12317, #12318, #12354, #12355, #12356, #12357, #12358, #12359, #12381, #12392, #12393, #12394, #12395, #12396, #12398, #12399, #12400, #12402, #12403, #12439, #12440, #12441, #12442, #12443, #12446, #12452, #12454, #12455, #12475, #12493, #12505, #12506, #12507, #12511, #12513, #12554, #12555 | condizione ridondante × 123; a parità di distanza, si tiene la prima nell'ordine del file × 19 |
| RHS=REL-L, soglia 0 | #11739 `REL-L <- (ERECTED<=0, ID<=1, LANES<=1.2, LOCATION<=12, MATERIAL<=4, T-OR-D<=12) [RHS<=0]` | #11832, #12004, #12098, #12170, #12292 | condizione ridondante × 4; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #12025 `REL-L <- (ERECTED<=0, LANES<=1.2, LOCATION<=2, MATERIAL<=4) [RHS<=0]` | #11740, #11780, #12121, #12527, #12531 | condizione ridondante × 5 |
| RHS=REL-L, soglia 0 | #11772 `REL-L <- (ERECTED<=0, LOCATION<=3, MATERIAL<=4, TYPE<=6) [RHS<=0]` | #12207, #12279, #12280, #12322, #12350 | condizione ridondante × 5 |
| RHS=REL-L, soglia 0 | #11813 `REL-L <- (CLEAR-G<=12, LENGTH<=120, LOCATION<=1, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #11790, #11814, #11853, #11854, #11981, #11983, #11984, #12376, #12377 | condizione ridondante × 6; a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 0 | #11905 `REL-L <- (CLEAR-G<=12, ID<=1, LENGTH<=10, LOCATION<=12, TYPE<=5) [RHS<=0]` | #11822, #11875, #11982, #12017, #12144, #12342, #12374, #12532, #12533 | a parità di distanza, si tiene la prima nell'ordine del file × 5; condizione ridondante × 4 |
| RHS=REL-L, soglia 0 | #11825 `REL-L <- (ERECTED<=12, LENGTH<=20, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #11824, #11829, #12062, #12545 | condizione ridondante × 3; a parità di distanza, si tiene la prima nell'ordine del file × 1 |
| RHS=REL-L, soglia 0 | #12258 `REL-L <- (ERECTED<=1, LANES<=1.2, LENGTH<=90, TYPE<=4) [RHS<=0]` | #11858, #11860, #11936, #11963, #11966, #12020, #12034, #12036, #12040, #12076, #12171, #12173, #12180, #12182, #12214, #12216, #12239, #12241, #12289, #12291, #12311, #12313, #12316, #12380, #12382, #12424, #12451, #12453, #12474, #12476, #12510, #12512 | condizione ridondante × 32 |
| RHS=REL-L, soglia 0 | #11876 `REL-L <- (ID<=1, LANES<=1.2, LENGTH<=60, PURPOSE<=6, T-OR-D<=12, TYPE<=5) [RHS<=0]` | #12024, #12360, #12459 | a parità di distanza, si tiene la prima nell'ordine del file × 2; condizione ridondante × 1 |
| RHS=REL-L, soglia 0 | #11877 `REL-L <- (ERECTED<=0, ID<=1, LOCATION<=12, PURPOSE<=6, T-OR-D<=12, TYPE<=6) [RHS<=0]` | #12074, #12200, #12348 | a parità di distanza, si tiene la prima nell'ordine del file × 3 |
| RHS=REL-L, soglia 0 | #12016 `REL-L <- (CLEAR-G<=12, ID<=1, LENGTH<=120, PURPOSE<=6, TYPE<=4) [RHS<=0]` | #12103, #12478 | condizione ridondante × 2 |
| RHS=REL-L, soglia 0 | #12138 `REL-L <- (CLEAR-G<=12, LENGTH<=0, LOCATION<=2, SPAN<=5) [RHS<=0]` | #12426, #12427 | condizione ridondante × 2 |
| RHS=TYPE, soglia 8 | #12570 `TYPE <- (CLEAR-G<=12, ID<=1, LOCATION<=2) [RHS<=8]` | #12567 | condizione ridondante × 1 |

## Esempio di regole NON fuse

Due regole dello stesso gruppo (RHS=MATERIAL, soglia RHS=5) restano separate:

| # | regola | donatori |
|---:|---|---:|
| 9104 | `MATERIAL <- (LANES<=1.2) [RHS<=5]` | 84 |
| 9111 | `MATERIAL <- (SPAN<=12) [RHS<=5]` | 178 |

Copertura: Cov(A→B) = 100.00%, Cov(B→A) = 47.40%; il minimo è 47.40%, sotto la soglia 80%. Le soglie selezionano donatori troppo diversi: restano separate.

Con la stessa struttura LHS (`{name, phone, type}`) ci sono anche #4 e #5: donatori 1 e 2, nessuno in comune, quindi restano separate. Il supporto è piccolo, ma la divergenza è netta.

## Impatto atteso sui tempi

Se il costo dominante di RENUVER è quadratico nel numero di regole, passare da 14711 a 12552 regole riduce il termine quadratico di circa **1.4 volte** ((14711/12552)²). È una stima del termine dominante, non una misura: il tempo reale dipende anche dal numero di controlli per regola, dalla lunghezza delle regole e dall'implementazione. La misura vera richiede il test con il JAR di RENUVER.

## Limiti di questa prima esecuzione

- In questa esecuzione 12278 regole hanno donor set vuoto: 2 sono `name` e `addr` (nessun valore mancante nel dataset), le altre hanno condizioni LHS che nessuna coppia asimmetrica soddisfa su questa versione dei dati. Restano singleton: la copertura non è definita. Il metodo si potrà applicare anche a loro con una versione del dataset che renda mancanti più celle, oppure misurando l'equivalenza sul lato veto (LHS).
- Il raggruppamento usa la stessa soglia RHS esatta; le fasce vicine non sono state unite in questa prima esecuzione. La soglia 0 è sempre isolata.
- La copertura dipende dalla versione del dataset e dai valori mancanti; versioni diverse possono cambiare leggermente i cluster.
- La stima dei tempi è teorica; il confronto con il JAR di RENUVER è il prossimo passo e non è stato eseguito.

## File prodotti

- File RFD potato: `/home/gen/Documenti/Tirocinio/Semantic Pruning/output/bridges/bridges_14_1/soglia_12/rfd_potate_bridges_14_1_soglia_12.csv`
