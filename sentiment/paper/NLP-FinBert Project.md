# **Self-trained Fine-tuning of FinBERT on Philippine News Sources**

Chris Dominic Estreba, Marcus Joshua Tornea, Kyle Mica Uy Cana  
---

# Abstract

# I. Introduction

Investors and stakeholders now have easier access to vast financial information due to the growth of digital news and real-time media. As explained by Shao \[1\], investor sentiment and market behaviour are strongly influenced by news articles, commentaries, and analyst reports, where tone and framing affect decision-making. Traditional quantitative models based solely on historical data often fail to capture these effects, motivating the use of natural language processing (NLP) and sentiment analysis to extract richer indicators \[2\]. For example, Deveikyte et. al. \[2\] found that tweets have a stronger relationship with sentiment and market volatility than news articles, as social media allows timely publication and consumption. NLP also enables automated, large-scale extraction of sentiment, facilitating faster and more scalable analysis \[3\].

However, two major challenges arise in the application of sentiment analysis in finance. First, domain-specific vocabulary, jargon, and ambiguous phrasing often confuse generic sentiment tools and require interpretation from domain experts \[3\]. Consequently, lexicon-based methods and general NLP models may misclassify financial text because they lack the contextual understanding needed for specialised terminology. Training solely on a general corpus is therefore insufficient for financial-sentiment tasks. Second, there is a limited supply of publicly available, human-labelled financial-sentiment datasets, as creating such datasets requires expert annotation and is costly \[3\]. Prior research also highlights that publicly available datasets with entity-level sentiment labels are scarce, further constraining the development of domain-specific models \[4\].  
To address these challenges and improve performance, domain-specific models such as FinBERT were developed for financial sentiment analysis. This pretrained model has demonstrated stronger performance than traditional or general-domain models due to its training on financial corpora \[3\].

In this paper, the authors propose and evaluate a semi-supervised data-augmentation approach. The base FinBERT model is first used to automatically label a large collection of financial news, producing pseudo-labels accompanied by confidence scores. These pseudo-labels are filtered to retain only those with high confidence. Next, a human-annotated benchmark dataset (the Financial Phrase Bank) is combined with a stratified sample of the high-confidence pseudo-labelled news sentences to fine-tune FinBERT. Performance is compared against a baseline in which FinBERT is fine-tuned only on the original human-annotated dataset.

Although financial news is abundant and financial-sentiment analysis holds significant promise, accurately classifying sentiment remains challenging due to domain-specific language and the scarcity of large, labelled datasets. The findings show that augmenting small human-labelled datasets with high-quality pseudo-labelled news can substantially improve sentiment-classification performance in financial text.

# II. Related Works

According to Shao \[1\], market shifts are heavily influenced by investor reactions, which reflect in their trading behavior. Research shows that panic-driven and rapid responses typically arise from negative news due to potential market downturns, making markets more vulnerable to sudden drops. In contrast, positive news encourages market optimism even if often with a longer verification period before trading \[1\]. Behavioral finance studies also show that media coverage can influence investor sentiment. For instance, research on Chinese investors found that many rely more on external information sources and mass media than on historical financial data when evaluating their assets \[5\]. These findings suggest that the sentiment found in news articles or social-media posts can reflect overall investor mood or market sentiment, and may offer signals that traditional numerical data does not capture.

Earlier work in financial sentiment analysis mainly used financial dictionaries, lexicon-based methods, or simple machine-learning classifiers. However, these techniques often struggled to accurately determine the sentiment of financial text because they could not fully understand context and frequently misinterpreted domain-specific terms \[6\]. Although these traditional approaches provided the foundation for later research, they have limitations. Financial terminology often depends on context, and general-purpose lexicons cannot always capture this nuance. For instance, the word “charge” is typically negative in everyday use, but in accounting it can be neutral or even positive depending on the financial event it refers to. Challenges like this highlight the need for models that can process language in a more context-aware manner.

The development of transformer-based models such as BERT marked a major improvement in how computers understand language. BERT is able to learn bidirectional context, which makes it effective for tasks like sentence-level sentiment classification \[1\]. In financial applications, researchers reported significant improvements in prediction accuracy, sometimes reaching around 70% when combining BERT with traditional machine-learning models to predict stock trends \[7\]. Models that are pre-trained or fine-tuned specifically on financial text perform even better because they learn financial jargon, domain-specific semantics, and subtle sentiment cues that general language models often miss \[7\]. FinBERT, a version of BERT fine-tuned on financial data, is now widely used for financial sentiment analysis. Studies show that FinBERT outperforms LSTM-based baselines on benchmark datasets such as the Financial Phrase Bank and the FiQA sentiment scoring dataset \[8\].

Since large, high-quality labeled financial text datasets are still limited, several researchers have begun exploring semi-supervised approaches. In these methods, unlabeled datasets are first processed using a pre-trained model to generate pseudo-labels, and these new labels are then added to the training data. This pseudo-labeling or self-labeling process has shown strong potential for improving model performance and generalization in many NLP tasks \[9\]. Recent studies have also applied sentiment analysis to large collections of financial news and used the extracted sentiment signals as features for predicting stock movements or market volatility \[10\].  
Despite these developments, several research gaps remain. First, Malo et. al. \[11\] points out that the sentiment of individual financial terms often differs from the sentiment expressed in a full sentence, which shows why sentence-level analysis is important for financial text. Second, only a few studies examine how adding pseudo-labeled samples to small human-annotated datasets affects classification accuracy—even though labeled financial datasets are still scarce because they require expert annotation \[12\]. Third, many financial sentiment datasets show class imbalance, which can reduce model performance. Noisy labels and uneven sentiment distributions can make this worse if they are not addressed properly \[13\].

Based on these gaps, our study contributes by:

1. Applying sentence-level pseudo-labeling to a large financial news corpus using FinBERT;  
2. Filtering pseudo-labels using high-confidence thresholds to reduce noise;  
3. Using stratified sampling to match the sentiment distribution of a benchmark dataset;  
4. Augmenting a human-labeled dataset with high-confidence pseudo-labeled samples and comparing performance against a baseline fine-tuned only on the human-labeled data.

# III. Experiment

At the outset, the FinBERT model prescribed by \[14\] was used as the base model for later fine-tuning, which is itself a BERT model fine-tuned on a sentiment-labelled dataset of analyst reports \[15\]. This BERT model was pretrained on a large financial corpus from multiple sources \[14\], as opposed to the pretraining on BooksCorpus and English Wikipedia for the original BERT \[16\], making it intrinsically specialized to the financial domain.

The base FinBERT model was further trained on the Financial Phrase Bank dataset, 

## **Datasets**

The fine-tuning sentiment-labelled dataset was not published as of this writing, but other financial sentiment-labelled datasets

# IV. Results

# V. Conclusion

# VI. References

\[1\]	Y. Shao, “The Impact of News Media Sentiment on Financial Markets,” SSRN Electronic Journal,   
2025, doi: https://doi.org/10.2139/ssrn.5236318.  
\[2\]	J. Deveikyte, H. Geman, C. Piccari, and A. Provetti, “A Sentiment Analysis Approach to the Prediction   
of Market Volatility,” ArXiv , Dec. 20, 2020\. https://doi.org/10.48550/arXiv.2012.05906  
\[3\]	D. Araci, “FinBERT: Financial Sentiment Analysis with Pre-trained Language Models  FinBERT:   
Financial Sentiment Analysis with Pre-trained Language Models,” Jun. 2019\. Available: https://doi.org/10.48550/arXiv.1908.10063  
\[4\]	Y. Tang et al., “FinEntity: Entity-level Sentiment Classification for Financial Texts \*,” Dec.  2023\.   
Accessed: Dec. 01, 2025\. \[Online\]. Available: https://aclanthology.org/2023.emnlp-main.956/  
\[5\]	W. Yang, D. Lin, and Z. Yi, “Impacts of the mass media effect on investor sentiment,” *Finance Research Letters*, vol. 22, pp. 1–4, Aug. 2017, doi: https://doi.org/10.1016/j.frl.2017.05.001.  
\[6\]	S. Krishnamoorthy, “Sentiment Analysis of Financial News Articles using Performance Indicators,” *arXiv (Cornell University)*, Nov. 2018, doi: https://doi.org/10.48550/arxiv.1811.11008.  
\[7\]	N. Yadav, “Enhancing Stock Trend Prediction Using BERT-Based Sentiment Analysis and Machine Learning Techniques,” *International Journal of Quantitative Research and Modeling*, vol. 5, no. 1, pp. 1–11, Apr. 2024, doi: https://doi.org/10.46336/ijqrm.v5i1.567.  
\[8\]	B. Peng, E. Chersoni, Y.-Y. Hsu, and C.-R. Huang, “Is Domain Adaptation Worth Your Investment? Comparing BERT and FinBERT on Financial Tasks,” *Proceedings of the Third Workshop on Economics and Natural Language Processing*, 2021, doi: https://doi.org/10.18653/v1/2021.econlp-1.5.  
\[9\]	M.-R. Amini, V. Feofanov, L. Pauletto, L. Hadjadj, E. Devijver, and Y. Maximov, “Self-Training: A Survey,” *arXiv (Cornell University)*, Feb. 14, 2025\. https://arxiv.org/abs/2202.12040  
\[10\]	P. Xiao, “Stock Market Prediction Based on Financial News, Text Data Mining, and Investor Sentiment Analysis,” *International Journal of Information System Modeling and Design*, vol. 15, no. 1, Jul. 2024, doi: https://doi.org/10.4018/ijismd.361593.  
\[11\]	P. Malo, A. Sinha, P. Takala, P. Korhonen, and J. Wallenius, “Good Debt or Bad Debt: Detecting Semantic Orientations in Economic Texts,” Jul. 2013, doi: https://doi.org/10.48550/arXiv.1307.5336.  
\[12\]	D. Araci, “FinBERT: Financial Sentiment Analysis with Pre-trained Language Models,” *arXiv (Cornell University)*, Aug. 27, 2019\. https://arxiv.org/abs/1908.10063?utm\_source=chatgpt.com  
\[13\]	V. Dogra, S. Verma, K. Verma, N. Jhanjhi, U. Ghosh, and D.-N. Le, “A Comparative Analysis of Machine Learning Models for Banking News Extraction by Multiclass Classification With Imbalanced Datasets of Financial News: Challenges and Solutions,” *International Journal of Interactive Multimedia and Artificial Intelligence*, vol. 7, no. 3, 2022, doi: https://doi.org/10.9781/ijimai.2022.02.002.  
\[14\]	Y. Yang, M. Anthony, and A. Huang, “FinBERT: A Pretrained Language Model for Financial Communications,” arXiv (Cornell University), Jun. 2020, doi: [https://doi.org/10.48550/arxiv.2006.08097](https://doi.org/10.48550/arxiv.2006.08097).  
\[15\]	A. H. Huang, A. Y. Zang, and R. Zheng, “Evidence on the Information Content of Text in Analyst Reports,” The Accounting Review, vol. 89, no. 6, pp. 2151–2180, Nov. 2014, doi: [https://doi.org/10.2308/accr-50833](https://doi.org/10.2308/accr-50833).  
\[17\]	J. Devlin, M.-W. Chang, K. Lee, and K. Toutanova, “BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding,” arXiv.org, 2019\. [https://arxiv.org/abs/1810.04805\#](https://arxiv.org/abs/1810.04805#)  
