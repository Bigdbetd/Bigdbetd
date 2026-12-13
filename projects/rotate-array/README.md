# Rotate Array · Technical Interview

This Python project rotates an integer array to the right by a nonnegative number of positions. The rotation modifies the original array in place.

## My approach

I compared copying into a second array with converting the input into a linked list. I kept the original array and implemented three manual reversals. For each reversal, two linked index nodes track the current positions. After normalizing the rotation count with modulo, the algorithm reverses the whole array, the first rotation-count elements, and the remaining elements.

The key challenge was preserving the original array and handling empty, single-element, and oversized-rotation cases while following the interview’s custom-node constraint. The broader trade-off was choosing between the extra storage of a copied array and the additional node bookkeeping. The final approach takes O(n) time and O(1) extra space.

## Stack and verification

Python 3, a custom Node class, manual swaps, and built-in assertions. There are no third-party dependencies.

```sh
python3 rotate_array.py
```

The script verifies six cases, including empty and single-element arrays, zero rotation, a rotation count larger than the array, and negative values in the input.

![Terminal demonstration showing six resulting arrays and the All tests passed message.](../../assets/rotate-array-demo.png)
