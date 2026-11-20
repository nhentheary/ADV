# Week 6 Class Notes: Evaluation Metrics for NLP and LLMs

**Name:** **NHEN Theary**

**Date:** November 13, 2026

## 1. Quick Summary of Metric Types

In class, we learned that there isn't just one metric to test language models. We pick metrics depending on the task:

1. **Classification & Exact Match:** Checks if the model picked the right label or gave the exact correct answer (e.g., Accuracy, F1, Exact Match).

2. **Word Overlap (Lexical):** Checks how many words match between the model's answer and the reference text (e.g., BLEU, ROUGE, METEOR).

3. **Meaning Match (Semantic):** Uses embeddings to see if the meaning matches, even with different words (e.g., BERTScore).

4. **Edit Errors:** Counts how many word or letter changes are needed to fix a mistake (e.g., WER, CER).

## 2. Classification & Exact Match Metrics

### Exact Match (EM)

* **What it does:** Checks if the predicted text is 100% identical to the reference answer.

* **Where to use it:** Question answering with short answers, math problems, or multiple-choice tests.

* **Scoring:** Gives a **1** if it matches word-for-word, and a **0** if it does not.

$$
EM = \frac{1}{N}\sum_{i=1}^{N} \text{score}_i
$$

* **Text Normalization:** Because small things like capital letters can cause an unfair score of 0, we usually clean the text first:

  * Make everything lowercase

  * Remove punctuation

  * Remove extra spaces

  * Remove small words like *"a"*, *"an"*, and *"the"*

* **Pros:** Very simple and quick to check short, clear facts.

* **Cons:** Too strict. If the student or model writes the right answer using slightly different words, it gets marked as completely wrong.

### Accuracy

* **What it does:** The percentage of all predictions that the model got right.

* **Formula:**

$$
\text{Accuracy} = \frac{TP + TN}{TP + TN + FP + FN}
$$

* **Terms:**

  * $TP$ (True Positive): Correctly predicted positive.

  * $TN$ (True Negative): Correctly predicted negative.

  * $FP$ (False Positive): Predicted positive, but it was negative.

  * $FN$ (False Negative): Predicted negative, but it was positive.

* **Pros:** Very easy to understand for basic classification.

* **Cons:** Misleading if one class has way more samples than another (class imbalance).

### Precision, Recall, and F1-Score

* **Precision:** When the model predicts positive, how often is it actually right?

$$
\text{Precision} = \frac{TP}{TP + FP}
$$

* **Recall:** Out of all the real positive examples, how many did the model find?

$$
\text{Recall} = \frac{TP}{TP + FN}
$$

* **F1-Score:** The balance (harmonic mean) between Precision and Recall. Useful when we care about both.

$$
F_1 = 2 \times \frac{\text{Precision} \times \text{Recall}}{\text{Precision} + \text{Recall}}
$$

* **Pros:** Much better than simple accuracy when the dataset is uneven.

* **Cons:** Needs clean labels to work properly.

## 3. Word-Overlap Metrics

### BLEU

* **What it does:** Originally made for machine translation. It looks at groups of words (n-grams) and checks how many appear in the reference text.

* **How it works:**

  1. Counts matching unigrams (single words), bigrams (2 words), etc.

  2. Uses a **Brevity Penalty (BP)** so the model cannot cheat by just writing very short answers.

$$
BP = \begin{cases} 1 & \text{if } c \ge r \\ e^{\left(1 - \frac{r}{c}\right)} & \text{if } c < r \end{cases}
$$

$$
\text{BLEU} = BP \times \exp\left(\sum_{n=1}^{N} w_n \ln p_n\right)
$$

* $c$ is the length of the model answer, and $r$ is the reference length.

* Usually $N = 4$ (up to 4-grams).

* **Pros:** Fast and standard for translation tasks.

* **Cons:** Only checks exact word matches; does not care if the sentence sounds natural or uses good synonyms.

### ROUGE

* **What it does:** Mainly used for text summarization. Unlike BLEU, which focuses on precision, ROUGE focuses on **recall**—how much of the main reference text got captured in the summary.

* **Common Versions:**

  * **ROUGE-1 / ROUGE-2:** Overlap of single words and two-word pairs.

  * **ROUGE-L:** Looks at the Longest Common Subsequence (words in the same order, even if there are words in between).

* **Pros:** Great for checking if a summary includes all the key points.

* **Cons:** A summary can get a high ROUGE score while still having factual mistakes or being completely made up.

### METEOR

* **What it does:** Also used for translation, but tries to fix BLEU's issues by matching stems (like *"run"* and *"running"*) and synonyms (like *"car"* and *"automobile"*).

* **Formula:** Combines precision and recall, but gives more weight to recall:

$$
F_{\text{mean}} = \frac{10 \cdot P \cdot R}{R + 9P}
$$

It also subtracts a penalty if the matching words are scattered in a messy order:

$$
\text{Penalty} = 0.5 \times \left(\frac{\text{chunks}}{m}\right)^3
$$

$$
\text{METEOR} = F_{\text{mean}} \times (1 - \text{Penalty})
$$

* **Pros:** Closer to how a human grades translation than BLEU.

* **Cons:** Only works well for languages that have good dictionary and synonym tools.

## 4. Meaning-Based Metric: BERTScore

* **What it does:** Instead of checking if the words look identical, BERTScore turns words into vectors (embeddings) using a pretrained BERT model and checks if the **meaning** is the same.

* **How it works:**

  1. Converts words into contextual vectors.

  2. Calculates cosine similarity between words:

$$
S_{ij} = \frac{x_i^T y_j}{\Vert{}x_i\Vert{} \Vert{}y_j\Vert{}}
$$

3. Pairs each word in the output with the most similar word in the reference to get Precision, Recall, and F1.

* **Pros:** Understands synonyms and paraphrasing really well.

* **Cons:** Slower to calculate because it needs to run a neural network; still cannot 100% guarantee that a fact is true.

## 5. Error Rate Metrics (Speech & OCR)

### Word Error Rate (WER)

* **What it does:** Standard metric for speech-to-text (ASR). It counts how many word-level mistakes occurred.

* **Formula:**

$$
\text{WER} = \frac{S + D + I}{N}
$$

* $S$: Substitutions (wrong word)

* $D$: Deletions (missing word)

* $I$: Insertions (extra word added)

* $N$: Total number of words in the reference

*Note: For WER, a lower score means fewer mistakes. 0 means perfect.*

### Character Error Rate (CER)

* **What it does:** Works the exact same way as WER, but counts mistakes letter by letter instead of word by word.

* **Where to use it:** OCR (reading text from images) and handwriting recognition.

$$
\text{CER} = \frac{S + D + I}{N}
$$

## 6. Comparative LLM Evaluation

### Why do we evaluate LLM outputs?

Different tasks need different kinds of good answers. For example, a correct answer in question answering needs to match a specific fact, while a good summary needs to capture the most important ideas from a longer text. When we test an LLM, we usually check:

* **Correctness:** Is the answer actually right?

* **Similarity:** Is the generated text close to the reference text?

* **Reliability:** Does the model give dependable results consistently?

Because no single metric can test all of these qualities at once, we have to pick the right tool for the job.

### Four ways to evaluate model outputs

1. **Exact or label-based correctness:** Metrics like Exact Match (EM), Accuracy, Precision, Recall, and F1-Score check if predictions match the correct labels or specific answers.

2. **Lexical similarity (word overlap):** BLEU, ROUGE, and METEOR look at matching words, word sequences (n-grams), or alignments between the output and the reference.

3. **Semantic similarity (meaning):** BERTScore uses embeddings to check if two texts share the same meaning, even when different vocabulary is used.

4. **Edit-based errors:** WER and CER count how many words or letters must be inserted, deleted, or substituted to correct the text.

### Metric comparison & limitations

| Metric | Main idea | Common task | Important limitation | 
| ----- | ----- | ----- | ----- | 
| **Exact Match (EM)** | Checks if the entire answer is identical to the reference | Extractive question answering | A correct answer with different wording gets marked wrong | 
| **Accuracy** | Proportion of correct predictions overall | Classification | Can look high even if the model performs poorly on small classes | 
| **Precision, Recall, & F1** | Measures true positives, missed positives, and their balance | Classification | Depends heavily on label balance and averaging methods | 
| **BLEU** | Measures modified n-gram precision | Machine translation | High word overlap does not guarantee the meaning is correct | 
| **ROUGE** | Measures overlap with key reference content | Text summarization | A high score does not guarantee the facts are accurate | 
| **METEOR** | Matches words, stems, synonyms, and word order | Machine translation | Relies heavily on language resources like dictionaries | 
| **BERTScore** | Compares contextual token embeddings | Text generation | High similarity does not prove the statement is factually true | 
| **WER** | Counts word-level editing mistakes | Speech transcription | Very sensitive to word separation and normalization rules | 
| **CER** | Counts character-level editing mistakes | OCR and transcription | Does not measure the actual meaning of the text | 

#### Example 1: Exact Match and different wording

* **Reference answer:** `Paris`

* **Model A:** `Paris` $\rightarrow$ Score: **1.0** (Exact match)

* **Model B:** `The capital of France is Paris` $\rightarrow$ Score: **0.0** (Marked wrong)

*Lesson:* Model A gets full credit because it matches word-for-word. Model B gets a zero because of the extra words, even though its answer is completely correct. This shows that Exact Match is often too strict for normal natural language.

#### Example 2: Word overlap and different meaning

* **Reference:** `The cat chased the mouse.`

* **Prediction:** `The mouse chased the cat.`

*Lesson:* Both sentences have the exact same words, so simple overlap metrics like ROUGE-1 give a high score. But the meaning is completely flipped because the roles swapped. Word overlap alone cannot tell us if an answer is truly right.

### Which metrics fit which NLP tasks?

| NLP Task | Metrics that can be used | 
| ----- | ----- | 
| **Extractive question answering** | Exact Match and token-level F1 | 
| **Text classification** | Accuracy, Precision, Recall, and F1-Score | 
| **Machine translation** | BLEU, METEOR, and BERTScore | 
| **Text summarization** | ROUGE, BERTScore, and factuality checks | 
| **Speech transcription** | WER and CER | 
| **OCR** | CER and WER | 

*Note:* These are general guidelines, not strict rules. For open-ended writing, human review is still needed because automated metrics cannot catch every logical or factual error.

### What I learned

From this comparison, I learned that each metric focuses on a different angle of model output. Some check exact correctness, some check word matching, some check general meaning, and others count typing or audio errors. Because of this, we shouldn't just pick a metric because it's popular—we should understand the specific task first and choose metrics that actually measure what matters.