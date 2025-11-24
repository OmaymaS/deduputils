import numpy as np

## Only using two hashes for demo purposes, the third would be the same.


def consolidate_dups(
    acc_images: list, groups_avg: list, groups_diff: list, groups_perceptual: list
) -> list:
    main_mat = np.zeros((len(acc_images), len(acc_images)))
    acc_images = np.array(acc_images)

    if groups_avg:
        avg_pos_list = get_idx_in_acc_images(acc_images, groups_avg)
        ## fill the np array with 1/0 values
        main_mat = fill_matrix(avg_pos_list, main_mat)

    ## diff
    if groups_diff:
        diff_pos_list = get_idx_in_acc_images(acc_images, groups_diff)
        ## fill the np array with 1/0 values
        main_mat = fill_matrix(diff_pos_list, main_mat)

    ## diff
    if groups_perceptual:
        perceptual_pos_list = get_idx_in_acc_images(acc_images, groups_perceptual)
        ## fill the np array with 1/0 values
        main_mat = fill_matrix(perceptual_pos_list, main_mat)

    dups = main_mat[main_mat.sum(axis=1) > 0] == 1
    result = [sorted(acc_images[row].tolist()) for row in dups]

    return result


def get_idx_in_acc_images(acc_images: np.array, groups_dup: list) -> list:
    ## sort inside each group or decide to pass sorted values as inputs
    groups_dup = [sorted(g) for g in groups_dup]
    ## find indecies
    pos_list = [
        1
        * np.isin(
            acc_images,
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
