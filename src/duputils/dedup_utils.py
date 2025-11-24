from dataclasses import dataclass
from itertools import chain
from typing import List

import numpy as np


@dataclass
class DeduplicationResult:
    winner: str
    losers: list


def identify_winner_item(duplicates_list: list) -> DeduplicationResult:
    """
    #### TODO: replace with service desk logic
    TEMPORARY LOGIC:
    Identify the winner item from a list of duplicates.

    Args:
        duplicates_list (list): List of duplicate items

    Returns:
        DeduplicationResult: includes the winner and the losers ids

    Example:
        ```
        > dup_list = ['a', 'b', 'c']
        > identify_winner_item(dup_list)

        > DeduplicationResult(winner='a', losers=['b', 'c'])
        ```
    """
    duplicates_list_sorted = sorted(duplicates_list)
    winner = duplicates_list_sorted[0]
    losers = duplicates_list_sorted[1:]
    return DeduplicationResult(winner, losers)


def consolidate_dups(
    duplicates_groups: List[list],
) -> List[list]:
    """
    Consolidate duplicate groups.

    Args:
        duplicates_groups (List[list]): all the confirmed duplicate groups (each sublist may include one or more item ids)

    Returns:
        List[list]: consolidated duplicate groups (merged groups based on intersections)

    Example:
        ```
        > consolidated_duplicates = consolidate_dups(
            duplicates_groups=[("a", "b"), ("b", "c"), ("m", "n")]
         )

        > [['a', 'b', 'c'], ['m', 'n']]
        ```

    """

    acc_ids = list(set(chain.from_iterable(duplicates_groups)))
    main_mat = np.zeros((len(acc_ids), len(acc_ids)))
    acc_ids = np.array(acc_ids)

    if duplicates_groups:
        avg_pos_list = get_idx_in_acc_ids(acc_ids, duplicates_groups)
        ## fill the np array with 1/0 values
        main_mat = fill_matrix(avg_pos_list, main_mat)

    dups = main_mat[main_mat.sum(axis=1) > 0] == 1
    result = [sorted(acc_ids[row].tolist()) for row in dups]

    return result


def get_idx_in_acc_ids(acc_ids: np.array, groups_dup: list) -> list:
    ## sort inside each group or decide to pass sorted values as inputs
    groups_dup = [sorted(g) for g in groups_dup]
    ## find indecies
    pos_list = [
        1
        * np.isin(
            acc_ids,
            g,
        )
        for g in groups_dup
    ]
    return pos_list


def fill_matrix(dup_positions_list: list, main_mat: np.array) -> np.array:
    for dup_list in dup_positions_list:
        intersections = np.logical_and(main_mat, dup_list).sum(axis=1)
        intersection_rows = np.where(intersections)[0]
        ## Case 1:  the given group intersects with at least one row in the main matrix
        if intersection_rows.size > 0:
            ## in case of intersection with multiple rows
            if len(intersection_rows) > 0:
                ## pick the first row as the main one and union all the rows in the intersection
                main_mat[intersection_rows[0]] = np.any(
                    main_mat[intersection_rows], axis=0
                )
                ## set the other rows to zeros
                main_mat[intersection_rows[1:]] = 0
            ## take the index of the first row in the intersection --> to be edited with the new values
            idx = intersection_rows[0]
        ## Case 2: the given group does not intersect with any row in the main matrix
        else:
            ## take the index of the first element in the given group --> corrresponds to the index of the row to be edited
            idx = dup_list.argmax()
        ## update the main matrix with the new values
        main_mat[idx] = np.logical_or(main_mat[idx], dup_list)
    return main_mat
