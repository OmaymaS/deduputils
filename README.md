# deduputils

Package including utils for deduplication logic.

# Getting started

```
poetry install
```

# Examples

```
import pandas as pd
from duputils import consolidate_dups, identify_winner_item

```

### 1- Read input data

```
## read input data 

duplicates_confirmed_df = pd.read_csv("data/input_01.csv")
duplicates_confirmed_list = list(
    zip(duplicates_confirmed_df["item_01"], duplicates_confirmed_df["item_02"])
)


> duplicates_confirmed_list

[('a', 'b'),
 ('b', 'c'),
 ('q', 'r'),
 ('s', 'a'),
 ('m', 'n'),
 ('h', 'p'),
 ('p', 'q')]

```

### 2- Consolidate pairs groups based on the intersections

Notice that here we'll get 3 groups from 7 pairs.

```

consolidated_duplicates = consolidate_dups(
    duplicates_groups=duplicates_confirmed_list,
)

> consolidated_duplicates

[['h', 'p', 'q', 'r'], ['a', 'b', 'c', 's'], ['m', 'n']]. 

```

### 3- select winner from each consolidated group.

:warning: the logic of selecting the winner here is a placeholder (taking the minimum value). The real logic is expected to be more complex.

```


result = []
for dup_list in consolidated_duplicates:
    winner = identify_winner_item(dup_list)
    result.append(winner)

> result

[
    DeduplicationResult(winner="h", losers=["p", "q", "r"]),
    DeduplicationResult(winner="a", losers=["b", "c", "s"]),
    DeduplicationResult(winner="m", losers=["n"]),
]


```

You may convert the result to a dict *(or dataframe)*

```
> [{"winner": res.winner, "losers": res.losers} for res in result]

[{'winner': 'a', 'losers': ['b', 'c']}, {'winner': 'm', 'losers': ['n']}]
```



