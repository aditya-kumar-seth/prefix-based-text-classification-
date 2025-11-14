import random
import numpy as np

class DataLoader:
    def __init__(self):
        self.datasets = {
            'imdb': self._generate_imdb_data,
            'news': self._generate_news_data
        }

    def load_dataset(self, dataset_id):
        """Load and return dataset"""
        if dataset_id in self.datasets:
            return self.datasets[dataset_id]()
        else:
            return self._generate_imdb_data()

    def _generate_imdb_data(self):
        """Generate realistic IMDb-like movie review data with noise and ambiguity"""
        random.seed(42)
        np.random.seed(42)

        positive_words = [
            'excellent', 'amazing', 'wonderful', 'fantastic', 'brilliant', 'outstanding',
            'superb', 'incredible', 'perfect', 'masterpiece', 'loved', 'beautiful',
            'great', 'best', 'awesome', 'impressive', 'extraordinary', 'remarkable',
            'enjoyed', 'compelling', 'engaging', 'entertaining', 'delightful'
        ]

        negative_words = [
            'terrible', 'awful', 'horrible', 'bad', 'worst', 'disappointing',
            'boring', 'waste', 'poor', 'dreadful', 'pathetic', 'useless',
            'mediocre', 'annoying', 'frustrating', 'weak', 'uninspired', 'forgettable',
            'failed', 'lacking', 'confusing', 'tedious', 'unconvincing'
        ]

        neutral_words = [
            'movie', 'film', 'story', 'plot', 'character', 'scene', 'acting',
            'director', 'cast', 'performance', 'script', 'cinematography',
            'production', 'watched', 'thought', 'seemed', 'overall', 'experience',
            'shows', 'features', 'depicts', 'presents', 'minutes', 'hour', 'long',
            'ending', 'beginning', 'middle', 'part', 'moment', 'time', 'way'
        ]

        # Ambiguous words that could be either positive or negative
        ambiguous_words = [
            'interesting', 'different', 'unique', 'unexpected', 'surprising',
            'unusual', 'average', 'okay', 'fine', 'decent', 'alright', 'watchable'
        ]

        texts = []
        labels = []

        # Generate 1000 positive reviews (with more realistic distribution)
        for i in range(1000):
            length = random.randint(50, 200)
            words = []
            
            for j in range(length):
                if j < 10:  # First few words - more mixed
                    word_type = random.choices(
                        [positive_words, neutral_words, ambiguous_words, negative_words],
                        weights=[0.45, 0.40, 0.10, 0.05]  # Some negative words even in positive reviews
                    )[0]
                else:
                    word_type = random.choices(
                        [positive_words, neutral_words, ambiguous_words, negative_words],
                        weights=[0.40, 0.35, 0.15, 0.10]  # More mixed overall
                    )[0]
                word = random.choice(word_type)
                words.append(word)
            
            texts.append(' '.join(words))
            # Add 3% label noise (some positive reviews mislabeled as negative)
            labels.append(0 if random.random() < 0.03 else 1)

        # Generate 1000 negative reviews (with more realistic distribution)
        for i in range(1000):
            length = random.randint(50, 200)
            words = []
            
            for j in range(length):
                if j < 10:  # First few words - more mixed
                    word_type = random.choices(
                        [negative_words, neutral_words, ambiguous_words, positive_words],
                        weights=[0.45, 0.40, 0.10, 0.05]  # Some positive words even in negative reviews
                    )[0]
                else:
                    word_type = random.choices(
                        [negative_words, neutral_words, ambiguous_words, positive_words],
                        weights=[0.40, 0.35, 0.15, 0.10]  # More mixed overall
                    )[0]
                word = random.choice(word_type)
                words.append(word)
            
            texts.append(' '.join(words))
            # Add 3% label noise (some negative reviews mislabeled as positive)
            labels.append(1 if random.random() < 0.03 else 0)

        # Shuffle
        combined = list(zip(texts, labels))
        random.shuffle(combined)
        texts, labels = zip(*combined)

        return list(texts), list(labels), ['Negative', 'Positive']

    def _generate_news_data(self):
        """Generate realistic news category data with overlapping vocabulary"""
        random.seed(42)
        np.random.seed(42)

        categories = {
            'tech': [
                'technology', 'software', 'computer', 'digital', 'internet', 'app',
                'startup', 'AI', 'data', 'cloud', 'cybersecurity', 'innovation',
                'algorithm', 'programming', 'developer', 'platform', 'silicon', 'tech',
                'Apple', 'Google', 'Microsoft', 'Amazon', 'device', 'smartphone'
            ],
            'sports': [
                'game', 'team', 'player', 'championship', 'score', 'coach',
                'season', 'tournament', 'athlete', 'victory', 'match', 'league',
                'basketball', 'football', 'soccer', 'baseball', 'competition', 'stadium',
                'training', 'defense', 'offense', 'win', 'loss', 'performance'
            ],
            'business': [
                'company', 'market', 'stock', 'investment', 'revenue', 'profit',
                'economy', 'financial', 'trade', 'corporate', 'CEO', 'business',
                'growth', 'industry', 'merger', 'acquisition', 'shareholder', 'earnings',
                'Apple', 'Google', 'Microsoft', 'Amazon', 'sales', 'quarter'
            ],
            'politics': [
                'government', 'election', 'president', 'congress', 'vote', 'policy',
                'senator', 'legislation', 'campaign', 'political', 'administration',
                'parliament', 'democracy', 'republican', 'democrat', 'bill', 'law', 'debate',
                'committee', 'reform', 'regulation', 'official', 'statement'
            ]
        }

        # Words that appear across multiple categories
        common_words = [
            'announced', 'reported', 'according', 'said', 'today', 'year',
            'new', 'recent', 'major', 'will', 'has', 'been', 'more', 'their',
            'this', 'that', 'with', 'from', 'about', 'would', 'could', 'should',
            'people', 'time', 'first', 'also', 'after', 'other', 'into', 'than',
            'them', 'these', 'some', 'make', 'what', 'many', 'such', 'news'
        ]

        # Get all category words for creating overlap
        all_category_words = []
        for words in categories.values():
            all_category_words.extend(words)

        texts = []
        labels = []
        label_names = list(categories.keys())

        for label_idx, (category, category_words) in enumerate(categories.items()):
            # Get words from other categories for noise
            other_category_words = [w for cat, words in categories.items() 
                                   if cat != category for w in words]
            
            for i in range(500):
                length = random.randint(50, 150)
                words = []
                
                for j in range(length):
                    if j < 15:  # First few words - still mostly category-specific but with noise
                        word_type = random.choices(
                            [category_words, common_words, other_category_words],
                            weights=[0.50, 0.40, 0.10]  # 10% wrong category words
                        )[0]
                    else:  # Later words - more mixed
                        word_type = random.choices(
                            [category_words, common_words, other_category_words],
                            weights=[0.35, 0.50, 0.15]  # Even more mixing
                        )[0]
                    word = random.choice(word_type)
                    words.append(word)
                
                texts.append(' '.join(words))
                # Add 2% label noise for multi-class classification
                if random.random() < 0.02:
                    wrong_label = random.choice([i for i in range(len(categories)) if i != label_idx])
                    labels.append(wrong_label)
                else:
                    labels.append(label_idx)

        # Shuffle
        combined = list(zip(texts, labels))
        random.shuffle(combined)
        texts, labels = zip(*combined)

        return list(texts), list(labels), [c.capitalize() for c in label_names]
