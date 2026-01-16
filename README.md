## Question

Construct an SLR(1) parser for the following grammar and show whether the grammar is SLR(1) or not by identifying any shift–reduce conflict.  
Also simulate the parsing process for the input string `id = id * id`.

### Grammar

(0) S' → S
(1) S → L = R
(2) S → R
(3) L → * R
(4) L → id
(5) R → L
