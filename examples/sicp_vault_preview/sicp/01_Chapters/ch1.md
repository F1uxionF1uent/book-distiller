# Chapter 1

<!-- uri: book://sicp/ch1/sec1.1/p1 -->

## 1.1 · A powerful programming language is more

> [!summary] Takeaway
> A powerful programming language is more than just a means for instructing a computer to perform tasks.

**Key:** A powerful programming language is more than just a means for instructing a computer to perform tasks. The language also serves as a framework within which we organize our ideas about processes.

<details><summary>Brief (verbatim)</summary>

- A powerful programming language is more than just a means for instructing a computer to perform tasks.
- The language also serves as a framework within which we organize our ideas about processes.

</details>

<details><summary>Full source</summary>

A powerful programming language is more than just a means for instructing a
computer to perform tasks.  The language also serves as a framework within
which we organize our ideas about processes.  Thus, when we describe a
language, we should pay particular attention to the means that the language
provides for combining simple ideas to form more complex ideas.  Every powerful
language has three mechanisms for accomplishing this:

</details>

<!-- uri: book://sicp/ch1/sec1.1/p2 -->

## 1.1 · primitive expressions , which represent the

> [!summary] Takeaway
> primitive expressions , which represent the simplest entities the language is concerned with,

**Key:** primitive expressions , which represent the simplest entities the language is concerned with, The source illustrates primitive expressions , which represent the.

<details><summary>Brief (verbatim)</summary>

- primitive expressions , which represent the simplest entities the language is concerned with,

</details>

<details><summary>Full source</summary>

primitive expressions ,
which represent the simplest entities the language is concerned with,

</details>

<!-- uri: book://sicp/ch1/sec1.1/p3 -->

## 1.1 · means of combination , by which

> [!summary] Takeaway
> means of combination , by which compound elements are built from simpler ones, and

**Key:** means of combination , by which compound elements are built from simpler ones, and The source illustrates means of combination , by which.

<details><summary>Brief (verbatim)</summary>

- means of combination , by which compound elements are built from simpler ones, and

</details>

<details><summary>Full source</summary>

means of combination ,
by which [[compound]] elements [[are]] built from simpler ones, and

</details>

<!-- uri: book://sicp/ch1/sec1.1/p4 -->

## 1.1 · means of abstraction , by which

> [!summary] Takeaway
> means of abstraction , by which compound elements can be named and manipulated as units.

**Key:** means of abstraction , by which compound elements can be named and manipulated as units. The source illustrates means of abstraction , by which.

<details><summary>Brief (verbatim)</summary>

- means of abstraction , by which compound elements can be named and manipulated as units.

</details>

<details><summary>Full source</summary>

means of abstraction ,
by which [[compound]] elements can be named and manipulated as units.

</details>

<!-- uri: book://sicp/ch1/sec1.1/p5 -->

## 1.1 · In programming, we deal with two

> [!summary] Takeaway
> In programming, we deal with two kinds of elements: procedures and data.

**Key:** In programming, we deal with two kinds of elements: procedures and data. (Later we will discover that they are really not so distinct.) Informally, data is “stuff” that we want to manipulate, and procedures are descriptions of the rules for manipulating the data.

<details><summary>Brief (verbatim)</summary>

- In programming, we deal with two kinds of elements: procedures and data.
- (Later we will discover that they are really not so distinct.) Informally, data is “stuff” that we want to manipulate, and procedures are descriptions of the rules for manipulating the data.

</details>

<details><summary>Full source</summary>

In programming, we deal with two kinds of elements: [[procedures]] and data. (Later
we will discover that they [[are]] really not so distinct.)  Informally, data is
“stuff” that we want to manipulate, and [[procedures]] [[are]] descriptions of the
rules for manipulating the data.  Thus, [[any]] powerful programming language
should be able to describe primitive data and primitive [[procedures]] and should
have methods for combining and abstracting [[procedures]] and data.

</details>

<!-- uri: book://sicp/ch1/sec1.1/p6 -->

## 1.1 · In this chapter we will deal

> [!summary] Takeaway
> In this chapter we will deal only with simple numerical data so that we can focus on the rules for building procedures.

**Key:** In this chapter we will deal only with simple numerical data so that we can focus on the rules for building procedures. 4 In later chapters we will see that these same rules allow us to build procedures to manipulate compound data as well.

<details><summary>Brief (verbatim)</summary>

- In this chapter we will deal only with simple numerical data so that we can focus on the rules for building procedures.
- 4 In later chapters we will see that these same rules allow us to build procedures to manipulate compound data as well.

</details>

<details><summary>Full source</summary>

In this chapter we will deal only with simple numerical data so that we can
focus on the rules for building [[procedures]]. 4 In later chapters we will see that these
same rules allow us to build [[procedures]] to manipulate [[compound]] data as well.

</details>

<!-- uri: book://sicp/ch1/sec1.1.1/p7 -->

## 1.1.1 · One easy way to get started

> [!summary] Takeaway
> One easy way to get started at programming is to examine some typical interactions with an interpreter for the Scheme dialect of Lisp.

**Key:** One easy way to get started at programming is to examine some typical interactions with an interpreter for the Scheme dialect of Lisp. Imagine that you are sitting at a computer terminal.

<details><summary>Brief (verbatim)</summary>

- One easy way to get started at programming is to examine some typical interactions with an interpreter for the Scheme dialect of Lisp.
- Imagine that you are sitting at a computer terminal.

</details>

<details><summary>Full source</summary>

[[One]] easy way to get started at programming is to examine some typical
interactions with an interpreter for the [[Scheme]] dialect of [[Lisp]].  [[Imagine]] that
you [[are]] sitting at a computer terminal.  You type an expression , and
the interpreter responds by displaying the result of its evaluating that expression.

</details>

<!-- uri: book://sicp/ch1/sec1.1.1/p8 -->

## 1.1.1 · One kind of primitive expression you

> [!summary] Takeaway
> One kind of primitive expression you might type is a number.

**Key:** One kind of primitive expression you might type is a number. (More precisely, the expression that you type consists of the numerals that represent the number in base 10.) If you present Lisp with a number

<details><summary>Brief (verbatim)</summary>

- One kind of primitive expression you might type is a number.
- (More precisely, the expression that you type consists of the numerals that represent the number in base 10.) If you present Lisp with a number

</details>

<details><summary>Full source</summary>

[[One]] kind of primitive expression you might type is a number.  (More precisely,
the expression that you type consists of the numerals that represent the number
in base 10.)  If you present [[Lisp]] with a number

</details>

<!-- uri: book://sicp/ch1/sec1.1.1/p9 -->

## 1.1.1 · 486

> [!summary] Takeaway
> 486

**Key:** 486 The source illustrates 486.

<details><summary>Brief (verbatim)</summary>

- 486

</details>

<details><summary>Full source</summary>

486

</details>

```
486
```

<!-- uri: book://sicp/ch1/sec1.1.1/p10 -->

## 1.1.1 · the interpreter will respond by printing

> [!summary] Takeaway
> the interpreter will respond by printing 5

**Key:** the interpreter will respond by printing 5 The source illustrates the interpreter will respond by printing.

<details><summary>Brief (verbatim)</summary>

- the interpreter will respond by printing 5

</details>

<details><summary>Full source</summary>

the interpreter will respond by printing 5

</details>

<!-- uri: book://sicp/ch1/sec1.1.1/p11 -->

## 1.1.1 · 486

> [!summary] Takeaway
> 486

**Key:** 486 The source illustrates 486.

<details><summary>Brief (verbatim)</summary>

- 486

</details>

<details><summary>Full source</summary>

486

</details>

```
486
```

<!-- uri: book://sicp/ch1/sec1.1.1/p12 -->

## 1.1.1 · Expressions representing numbers may be combined

> [!summary] Takeaway
> Expressions representing numbers may be combined with an expression representing a primitive procedure (such as + or * ) to form a compound expression that represents the application of the procedure to those numbers.

**Key:** Expressions representing numbers may be combined with an expression representing a primitive procedure (such as + or * ) to form a compound expression that represents the application of the procedure to those numbers. For example:

<details><summary>Brief (verbatim)</summary>

- Expressions representing numbers may be combined with an expression representing a primitive procedure (such as + or * ) to form a compound expression that represents the application of the procedure to those numbers.
- For example:

</details>

<details><summary>Full source</summary>

Expressions representing numbers may be combined with an expression
representing a primitive procedure (such as + or * ) to form a
[[compound]] expression that represents the application of the procedure to those
numbers.  For example:

</details>

<!-- uri: book://sicp/ch1/sec1.1.1/p13 -->

## 1.1.1 · (+ 137 349) 486 (- 1000

> [!summary] Takeaway
> (+ 137 349) 486 (- 1000 334) 666 (* 5 99) 495 (/ 10 5) 2 (+ 2.7 10) 12.7

**Key:** (+ 137 349) 486 (- 1000 334) 666 (* 5 99) 495 (/ 10 5) 2 (+ 2.7 10) 12.7 The source illustrates (+ 137 349) 486 (- 1000.

<details><summary>Brief (verbatim)</summary>

- (+ 137 349) 486 (- 1000 334) 666 (* 5 99) 495 (/ 10 5) 2 (+ 2.7 10) 12.7

</details>

<details><summary>Full source</summary>

(+ 137 349)
486

(- 1000 334)
666

(* 5 99)
495

(/ 10 5)
2

(+ 2.7 10)
12.7

</details>

```scheme
(+ 137 349)
486

(- 1000 334)
666

(* 5 99)
495

(/ 10 5)
2

(+ 2.7 10)
12.7
```

<!-- uri: book://sicp/ch1/sec1.1.1/p14 -->

## 1.1.1 · Expressions such as these, formed by

> [!summary] Takeaway
> Expressions such as these, formed by delimiting a list of expressions within parentheses in order to denote procedure application, are called combinations .

**Key:** Expressions such as these, formed by delimiting a list of expressions within parentheses in order to denote procedure application, are called combinations . The leftmost element in the list is called the operator , and the other elements are called operands .

<details><summary>Brief (verbatim)</summary>

- Expressions such as these, formed by delimiting a list of expressions within parentheses in order to denote procedure application, are called combinations .
- The leftmost element in the list is called the operator , and the other elements are called operands .

</details>

<details><summary>Full source</summary>

Expressions such as these, formed by delimiting a list of expressions within
parentheses in order to denote procedure application, [[are]] called combinations .  The leftmost element in the list is called the operator , and the other elements [[are]] called operands .  The
value of a combination is obtained by applying the procedure specified by the
operator to the arguments that [[are]] the values of the operands.

</details>

<!-- uri: book://sicp/ch1/sec1.1.1/p15 -->

## 1.1.1 · The convention of placing the operator

> [!summary] Takeaway
> The convention of placing the operator to the left of the operands is known as prefix notation , and it may be somewhat confusing at first because it departs significantly from the customary mathematical convention.

**Key:** The convention of placing the operator to the left of the operands is known as prefix notation , and it may be somewhat confusing at first because it departs significantly from the customary mathematical convention. Prefix notation has several advantages, however.

<details><summary>Brief (verbatim)</summary>

- The convention of placing the operator to the left of the operands is known as prefix notation , and it may be somewhat confusing at first because it departs significantly from the customary mathematical convention.
- Prefix notation has several advantages, however.

</details>

<details><summary>Full source</summary>

The convention of placing the operator to the left of the operands is known as [[prefix]] notation , and it may be somewhat confusing at first because it
departs significantly from the customary mathematical convention.  [[Prefix]]
notation has several advantages, however.  [[One]] of them is that it can
accommodate [[procedures]] that may take an arbitrary number of arguments, as in
the following examples:

</details>

<!-- uri: book://sicp/ch1/sec1.1.1/p16 -->

## 1.1.1 · (+ 21 35 12 7) 75

> [!summary] Takeaway
> (+ 21 35 12 7) 75 (* 25 4 12) 1200

**Key:** (+ 21 35 12 7) 75 (* 25 4 12) 1200 The source illustrates (+ 21 35 12 7) 75.

<details><summary>Brief (verbatim)</summary>

- (+ 21 35 12 7) 75 (* 25 4 12) 1200

</details>

<details><summary>Full source</summary>

(+ 21 35 12 7)
75

(* 25 4 12)
1200

</details>

```scheme
(+ 21 35 12 7)
75

(* 25 4 12)
1200
```

<!-- uri: book://sicp/ch1/sec1.1.1/p17 -->

## 1.1.1 · No ambiguity can arise, because the

> [!summary] Takeaway
> No ambiguity can arise, because the operator is always the leftmost element and the entire combination is delimited by the parentheses.

**Key:** No ambiguity can arise, because the operator is always the leftmost element and the entire combination is delimited by the parentheses. The source illustrates no ambiguity can arise, because the.

<details><summary>Brief (verbatim)</summary>

- No ambiguity can arise, because the operator is always the leftmost element and the entire combination is delimited by the parentheses.

</details>

<details><summary>Full source</summary>

No ambiguity can arise, because the operator is always the leftmost element and
the entire combination is delimited by the parentheses.

</details>

<!-- uri: book://sicp/ch1/sec1.1.1/p18 -->

## 1.1.1 · A second advantage of prefix notation

> [!summary] Takeaway
> A second advantage of prefix notation is that it extends in a straightforward way to allow combinations to be nested , that is, to have combinations whose elements are themselves combinations:

**Key:** A second advantage of prefix notation is that it extends in a straightforward way to allow combinations to be nested , that is, to have combinations whose elements are themselves combinations: The source illustrates a second advantage of prefix notation.

<details><summary>Brief (verbatim)</summary>

- A second advantage of prefix notation is that it extends in a straightforward way to allow combinations to be nested , that is, to have combinations whose elements are themselves combinations:

</details>

<details><summary>Full source</summary>

A second advantage of [[prefix]] notation is that it extends in a straightforward
way to allow combinations to be nested , that is, to have combinations whose
elements [[are]] themselves combinations:

</details>

<!-- uri: book://sicp/ch1/sec1.1.1/p19 -->

## 1.1.1 · (+ (* 3 5) (- 10

> [!summary] Takeaway
> (+ (* 3 5) (- 10 6)) 19

**Key:** (+ (* 3 5) (- 10 6)) 19 The source illustrates (+ (* 3 5) (- 10.

<details><summary>Brief (verbatim)</summary>

- (+ (* 3 5) (- 10 6)) 19

</details>

<details><summary>Full source</summary>

(+ (* 3 5) (- 10 6))
19

</details>

```scheme
(+ (* 3 5) (- 10 6))
19
```

<!-- uri: book://sicp/ch1/sec1.1.1/p20 -->

## 1.1.1 · There is no limit (in principle)

> [!summary] Takeaway
> There is no limit (in principle) to the depth of such nesting and to the overall complexity of the expressions that the Lisp interpreter can evaluate.

**Key:** There is no limit (in principle) to the depth of such nesting and to the overall complexity of the expressions that the Lisp interpreter can evaluate. It is we humans who get confused by still relatively simple expressions such as

<details><summary>Brief (verbatim)</summary>

- There is no limit (in principle) to the depth of such nesting and to the overall complexity of the expressions that the Lisp interpreter can evaluate.
- It is we humans who get confused by still relatively simple expressions such as

</details>

<details><summary>Full source</summary>

There is no limit (in principle) to the depth of such nesting and to the
overall complexity of the expressions that the [[Lisp]] interpreter can [[evaluate]].
It is we humans who get confused by still relatively simple expressions such as

</details>

<!-- uri: book://sicp/ch1/sec1.1.1/p21 -->

## 1.1.1 · (+ (* 3 (+ (* 2

> [!summary] Takeaway
> (+ (* 3 (+ (* 2 4) (+ 3 5))) (+ (- 10 7) 6))

**Key:** (+ (* 3 (+ (* 2 4) (+ 3 5))) (+ (- 10 7) 6)) The source illustrates (+ (* 3 (+ (* 2.

<details><summary>Brief (verbatim)</summary>

- (+ (* 3 (+ (* 2 4) (+ 3 5))) (+ (- 10 7) 6))

</details>

<details><summary>Full source</summary>

(+ (* 3 (+ (* 2 4) (+ 3 5))) (+ (- 10 7) 6))

</details>

```scheme
(+ (* 3 (+ (* 2 4) (+ 3 5))) (+ (- 10 7) 6))
```

<!-- uri: book://sicp/ch1/sec1.1.1/p22 -->

## 1.1.1 · which the interpreter would readily evaluate

> [!summary] Takeaway
> which the interpreter would readily evaluate to be 57.

**Key:** which the interpreter would readily evaluate to be 57. We can help ourselves by writing such an expression in the form

<details><summary>Brief (verbatim)</summary>

- which the interpreter would readily evaluate to be 57.
- We can help ourselves by writing such an expression in the form

</details>

<details><summary>Full source</summary>

which the interpreter would readily [[evaluate]] to be 57.  We can help ourselves
by writing such an expression in the form

</details>

<!-- uri: book://sicp/ch1/sec1.1.1/p23 -->

## 1.1.1 · (+ (* 3 (+ (* 2

> [!summary] Takeaway
> (+ (* 3 (+ (* 2 4) (+ 3 5))) (+ (- 10 7) 6))

**Key:** (+ (* 3 (+ (* 2 4) (+ 3 5))) (+ (- 10 7) 6)) The source illustrates (+ (* 3 (+ (* 2.

<details><summary>Brief (verbatim)</summary>

- (+ (* 3 (+ (* 2 4) (+ 3 5))) (+ (- 10 7) 6))

</details>

<details><summary>Full source</summary>

(+ (* 3
      (+ (* 2 4)
         (+ 3 5)))
   (+ (- 10 7)
      6))

</details>

```scheme
(+ (* 3
      (+ (* 2 4)
         (+ 3 5)))
   (+ (- 10 7)
      6))
```

<!-- uri: book://sicp/ch1/sec1.1.1/p24 -->

## 1.1.1 · following a formatting convention known as

> [!summary] Takeaway
> following a formatting convention known as pretty-printing , in which each long combination is written so that the operands are aligned vertically.

**Key:** following a formatting convention known as pretty-printing , in which each long combination is written so that the operands are aligned vertically. The resulting indentations display clearly the structure of the expression.

<details><summary>Brief (verbatim)</summary>

- following a formatting convention known as pretty-printing , in which each long combination is written so that the operands are aligned vertically.
- The resulting indentations display clearly the structure of the expression.

</details>

<details><summary>Full source</summary>

following a formatting convention known as pretty-printing , in which
each long combination is written so that the operands [[are]] aligned vertically.
The resulting indentations display clearly the structure of the
expression. 6

</details>

<!-- uri: book://sicp/ch1/sec1.1.1/p25 -->

## 1.1.1 · Even with complex expressions, the interpreter

> [!summary] Takeaway
> Even with complex expressions, the interpreter always operates in the same basic cycle: It reads an expression from the terminal, evaluates the expression, and prints the result.

**Key:** Even with complex expressions, the interpreter always operates in the same basic cycle: It reads an expression from the terminal, evaluates the expression, and prints the result. This mode of operation is often expressed by saying that the interpreter runs in a read-eval-print loop .

<details><summary>Brief (verbatim)</summary>

- Even with complex expressions, the interpreter always operates in the same basic cycle: It reads an expression from the terminal, evaluates the expression, and prints the result.
- This mode of operation is often expressed by saying that the interpreter runs in a read-eval-print loop .

</details>

<details><summary>Full source</summary>

[[Even]] with complex expressions, the interpreter always operates in the same
basic cycle: It reads an expression from the terminal, evaluates the
expression, and prints the result.  This mode of operation is often expressed
by saying that the interpreter runs in a [[read-eval-print]] loop .
Observe in particular that it is not necessary to explicitly instruct the
interpreter to print the value of the expression. 7

</details>

<!-- uri: book://sicp/ch1/sec1.1.2/p26 -->

## 1.1.2 · A critical aspect of a programming

> [!summary] Takeaway
> A critical aspect of a programming language is the means it provides for using names to refer to computational objects.

**Key:** A critical aspect of a programming language is the means it provides for using names to refer to computational objects. We say that the name identifies a variable whose value is the object.

<details><summary>Brief (verbatim)</summary>

- A critical aspect of a programming language is the means it provides for using names to refer to computational objects.
- We say that the name identifies a variable whose value is the object.

</details>

<details><summary>Full source</summary>

A critical aspect of a programming language is the means it provides for using
names to refer to computational objects.  We say that the name identifies a variable whose value is the object.

</details>

<!-- uri: book://sicp/ch1/sec1.1.2/p27 -->

## 1.1.2 · In the Scheme dialect of Lisp

> [!summary] Takeaway
> In the Scheme dialect of Lisp, we name things with define .

**Key:** In the Scheme dialect of Lisp, we name things with define . Typing

<details><summary>Brief (verbatim)</summary>

- In the Scheme dialect of Lisp, we name things with define .
- Typing

</details>

<details><summary>Full source</summary>

In the [[Scheme]] dialect of [[Lisp]], we name things with define .  Typing

</details>

<!-- uri: book://sicp/ch1/sec1.1.2/p28 -->

## 1.1.2 · (define size 2)

> [!summary] Takeaway
> (define size 2)

**Key:** (define size 2) The source illustrates (define size 2).

<details><summary>Brief (verbatim)</summary>

- (define size 2)

</details>

<details><summary>Full source</summary>

(define size 2)

</details>

```scheme
(define size 2)
```

<!-- uri: book://sicp/ch1/sec1.1.2/p29 -->

## 1.1.2 · causes the interpreter to associate the

> [!summary] Takeaway
> causes the interpreter to associate the value 2 with the name size .

**Key:** causes the interpreter to associate the value 2 with the name size . 8 Once the name size has been associated with the number 2, we can refer to the value 2 by name:

<details><summary>Brief (verbatim)</summary>

- causes the interpreter to associate the value 2 with the name size .
- 8 Once the name size has been associated with the number 2, we can refer to the value 2 by name:

</details>

<details><summary>Full source</summary>

causes the interpreter to associate the value 2 with the name size . 8 Once
the name size has been associated with the number 2, we can refer to the
value 2 by name:

</details>

<!-- uri: book://sicp/ch1/sec1.1.2/p30 -->

## 1.1.2 · size 2 (* 5 size) 10

> [!summary] Takeaway
> size 2 (* 5 size) 10

**Key:** size 2 (* 5 size) 10 The source illustrates size 2 (* 5 size) 10.

<details><summary>Brief (verbatim)</summary>

- size 2 (* 5 size) 10

</details>

<details><summary>Full source</summary>

size
2

(* 5 size)
10

</details>

```scheme
size
2

(* 5 size)
10
```

<!-- uri: book://sicp/ch1/sec1.1.2/p31 -->

## 1.1.2 · Here are further examples of the

> [!summary] Takeaway
> Here are further examples of the use of define :

**Key:** Here are further examples of the use of define : The source illustrates here are further examples of the.

<details><summary>Brief (verbatim)</summary>

- Here are further examples of the use of define :

</details>

<details><summary>Full source</summary>

[[Here]] [[are]] further examples of the [[use]] of define :

</details>

<!-- uri: book://sicp/ch1/sec1.1.2/p32 -->

## 1.1.2 · (define pi 3.14159) (define radius 10)

> [!summary] Takeaway
> (define pi 3.14159) (define radius 10) (* pi (* radius radius)) 314.159 (define circumference (* 2 pi radius)) circumference 62.8318

**Key:** (define pi 3.14159) (define radius 10) (* pi (* radius radius)) 314.159 (define circumference (* 2 pi radius)) circumference 62.8318 The source illustrates (define pi 3.14159) (define radius 10).

<details><summary>Brief (verbatim)</summary>

- (define pi 3.14159) (define radius 10) (* pi (* radius radius)) 314.159 (define circumference (* 2 pi radius)) circumference 62.8318

</details>

<details><summary>Full source</summary>

(define pi 3.14159)
(define radius 10)

(* pi (* radius radius))
314.159

(define circumference (* 2 pi radius))

circumference
62.8318

</details>

```scheme
(define pi 3.14159)
(define radius 10)

(* pi (* radius radius))
314.159

(define circumference (* 2 pi radius))

circumference
62.8318
```

<!-- uri: book://sicp/ch1/sec1.1.2/p33 -->

## 1.1.2 · Define is our language’s simplest means

> [!summary] Takeaway
> Define is our language’s simplest means of abstraction, for it allows us to use simple names to refer to the results of compound operations, such as the circumference computed above.

**Key:** Define is our language’s simplest means of abstraction, for it allows us to use simple names to refer to the results of compound operations, such as the circumference computed above. In general, computational objects may have very complex structures, and it would be extremely inconvenient to have to remember and repeat their details each time we want to use them.

<details><summary>Brief (verbatim)</summary>

- Define is our language’s simplest means of abstraction, for it allows us to use simple names to refer to the results of compound operations, such as the circumference computed above.
- In general, computational objects may have very complex structures, and it would be extremely inconvenient to have to remember and repeat their details each time we want to use them.

</details>

<details><summary>Full source</summary>

Define is our language’s simplest means of abstraction, for it allows us
to [[use]] simple names to refer to the results of [[compound]] operations, such as the circumference computed above.  In general, computational objects may
have very complex structures, and it would be extremely inconvenient to have to
remember and repeat their details each time we want to [[use]] them.  [[Indeed]],
complex programs [[are]] constructed by building, step by step, computational
objects of increasing complexity. The interpreter makes this step-by-step
program construction particularly convenient because name-object associations
can be created incrementally in successive interactions.  This feature
encourages the incremental development and testing of programs and is largely
responsible for the fact that a [[Lisp]] program usually consists of a large number
of relatively simple [[procedures]].

</details>

<!-- uri: book://sicp/ch1/sec1.1.2/p34 -->

## 1.1.2 · It should be clear that the

> [!summary] Takeaway
> It should be clear that the possibility of associating values with symbols and later retrieving them means that the interpreter must maintain some sort of memory that keeps track of the name-object pairs.

**Key:** It should be clear that the possibility of associating values with symbols and later retrieving them means that the interpreter must maintain some sort of memory that keeps track of the name-object pairs. This memory is called the environment (more precisely the global environment , since we will see later that a computation may involve a number of different environments).

<details><summary>Brief (verbatim)</summary>

- It should be clear that the possibility of associating values with symbols and later retrieving them means that the interpreter must maintain some sort of memory that keeps track of the name-object pairs.
- This memory is called the environment (more precisely the global environment , since we will see later that a computation may involve a number of different environments).

</details>

<details><summary>Full source</summary>

It should be clear that the possibility of associating values with symbols and
later retrieving them means that the interpreter must maintain some sort of
memory that keeps track of the name-object pairs.  This memory is called the environment (more precisely the global environment , since
we will see later that a computation may involve a number of different
environments). 9

</details>

<!-- uri: book://sicp/ch1/sec1.1.3/p35 -->

## 1.1.3 · One of our goals in this

> [!summary] Takeaway
> One of our goals in this chapter is to isolate issues about thinking procedurally.

**Key:** One of our goals in this chapter is to isolate issues about thinking procedurally. As a case in point, let us consider that, in evaluating combinations, the interpreter is itself following a procedure.

<details><summary>Brief (verbatim)</summary>

- One of our goals in this chapter is to isolate issues about thinking procedurally.
- As a case in point, let us consider that, in evaluating combinations, the interpreter is itself following a procedure.

</details>

<details><summary>Full source</summary>

[[One]] of our goals in this chapter is to isolate issues about thinking
procedurally.  As a case in point, let us consider that, in evaluating
combinations, the interpreter is itself following a procedure.

</details>

<!-- uri: book://sicp/ch1/sec1.1.3/p36 -->

## 1.1.3 · To evaluate a combination, do the

> [!summary] Takeaway
> To evaluate a combination, do the following: Evaluate the subexpressions of the combination.

**Key:** To evaluate a combination, do the following: Evaluate the subexpressions of the combination. Apply the procedure that is the value of the leftmost subexpression (the operator) to the arguments that are the values of the other subexpressions (the operands).

<details><summary>Brief (verbatim)</summary>

- To evaluate a combination, do the following: Evaluate the subexpressions of the combination.
- Apply the procedure that is the value of the leftmost subexpression (the operator) to the arguments that are the values of the other subexpressions (the operands).

</details>

<details><summary>Full source</summary>

To [[evaluate]] a combination, do the following: [[Evaluate]] the subexpressions of the combination. [[Apply]] the procedure that is the value of the leftmost subexpression (the
operator) to the arguments that [[are]] the values of the other subexpressions (the
operands).

</details>

<!-- uri: book://sicp/ch1/sec1.1.3/p37 -->

## 1.1.3 · Even this simple rule illustrates some

> [!summary] Takeaway
> Even this simple rule illustrates some important points about processes in general.

**Key:** Even this simple rule illustrates some important points about processes in general. First, observe that the first step dictates that in order to accomplish the evaluation process for a combination we must first perform the evaluation process on each element of the combination.

<details><summary>Brief (verbatim)</summary>

- Even this simple rule illustrates some important points about processes in general.
- First, observe that the first step dictates that in order to accomplish the evaluation process for a combination we must first perform the evaluation process on each element of the combination.

</details>

<details><summary>Full source</summary>

[[Even]] this simple rule illustrates some important points about processes in
general.  First, observe that the first step dictates that in order to
accomplish the evaluation process for a combination we must first perform the
evaluation process on each element of the combination.  Thus, the evaluation
rule is recursive in nature; that is, it includes, as [[one]] of its
steps, the need to invoke the rule itself. 10

</details>

<!-- uri: book://sicp/ch1/sec1.1.3/p38 -->

## 1.1.3 · Notice how succinctly the idea of

> [!summary] Takeaway
> Notice how succinctly the idea of recursion can be used to express what, in the case of a deeply nested combination, would otherwise be viewed as a rather complicated process.

**Key:** Notice how succinctly the idea of recursion can be used to express what, in the case of a deeply nested combination, would otherwise be viewed as a rather complicated process. For example, evaluating

<details><summary>Brief (verbatim)</summary>

- Notice how succinctly the idea of recursion can be used to express what, in the case of a deeply nested combination, would otherwise be viewed as a rather complicated process.
- For example, evaluating

</details>

<details><summary>Full source</summary>

Notice [[how]] succinctly the idea of recursion can be used to express what, in the
case of a deeply nested combination, would otherwise be viewed as a rather
complicated process.  For example, evaluating

</details>

<!-- uri: book://sicp/ch1/sec1.1.3/p39 -->

## 1.1.3 · (* (+ 2 (* 4 6))

> [!summary] Takeaway
> (* (+ 2 (* 4 6)) (+ 3 5 7))

**Key:** (* (+ 2 (* 4 6)) (+ 3 5 7)) The source illustrates (* (+ 2 (* 4 6)).

<details><summary>Brief (verbatim)</summary>

- (* (+ 2 (* 4 6)) (+ 3 5 7))

</details>

<details><summary>Full source</summary>

(* (+ 2 (* 4 6)) (+ 3 5 7))

</details>

```scheme
(* (+ 2 (* 4 6)) (+ 3 5 7))
```

<!-- uri: book://sicp/ch1/sec1.1.3/p40 -->

## 1.1.3 · requires that the evaluation rule be

> [!summary] Takeaway
> requires that the evaluation rule be applied to four different combinations.

**Key:** requires that the evaluation rule be applied to four different combinations. We can obtain a picture of this process by representing the combination in the form of a tree, as shown in Figure 1.1 .

<details><summary>Brief (verbatim)</summary>

- requires that the evaluation rule be applied to four different combinations.
- We can obtain a picture of this process by representing the combination in the form of a tree, as shown in Figure 1.1 .

</details>

<details><summary>Full source</summary>

requires that the evaluation rule be applied to four different combinations.
We can obtain a picture of this process by representing the combination in the
form of a [[tree]], as shown in [[Figure]] 1.1 .  Each combination is represented
by a node with branches corresponding to the operator and the operands of the
combination stemming from it.  The terminal nodes (that is, nodes with no
branches stemming from them) represent either operators or numbers.  [[Viewing]]
evaluation in terms of the [[tree]], we can [[imagine]] that the values of the operands
percolate upward, starting from the terminal nodes and then combining at higher
and higher levels.  In general, we shall see that recursion is a very powerful
technique for dealing with hierarchical, treelike objects.  In fact, the
“percolate values upward” form of the evaluation rule is an example of a
general kind of process known as [[tree]] accumulation .

</details>

<!-- uri: book://sicp/ch1/sec1.1.3/p41 -->

## 1.1.3 · Figure 1.1: Tree representation, showing the

> [!summary] Takeaway
> Figure 1.1: Tree representation, showing the value of each subcombination.

**Key:** Figure 1.1: Tree representation, showing the value of each subcombination. The source illustrates figure 1.1: tree representation, showing the.

<details><summary>Brief (verbatim)</summary>

- Figure 1.1: Tree representation, showing the value of each subcombination.

</details>

<details><summary>Full source</summary>

[[Figure]] 1.1: [[Tree]] representation, showing the value of each subcombination.

</details>

<!-- uri: book://sicp/ch1/sec1.1.3/p42 -->

## 1.1.3 · Next, observe that the repeated application

> [!summary] Takeaway
> Next, observe that the repeated application of the first step brings us to the point where we need to evaluate, not combinations, but primitive expressions such as numerals, built-in operators, or other names.

**Key:** Next, observe that the repeated application of the first step brings us to the point where we need to evaluate, not combinations, but primitive expressions such as numerals, built-in operators, or other names. We take care of the primitive cases by stipulating that

<details><summary>Brief (verbatim)</summary>

- Next, observe that the repeated application of the first step brings us to the point where we need to evaluate, not combinations, but primitive expressions such as numerals, built-in operators, or other names.
- We take care of the primitive cases by stipulating that

</details>

<details><summary>Full source</summary>

[[Next]], observe that the repeated application of the first step brings us to the
point where we need to [[evaluate]], not combinations, [[but]] primitive expressions
such as numerals, [[built-in]] operators, or other names.  We take care of the
primitive cases by stipulating that

</details>

<!-- uri: book://sicp/ch1/sec1.1.3/p43 -->

## 1.1.3 · the values of numerals are the

> [!summary] Takeaway
> the values of numerals are the numbers that they name,

**Key:** the values of numerals are the numbers that they name, The source illustrates the values of numerals are the.

<details><summary>Brief (verbatim)</summary>

- the values of numerals are the numbers that they name,

</details>

<details><summary>Full source</summary>

the values of numerals [[are]] the numbers that they name,

</details>

<!-- uri: book://sicp/ch1/sec1.1.3/p44 -->

## 1.1.3 · the values of built-in operators are

> [!summary] Takeaway
> the values of built-in operators are the machine instruction sequences that carry out the corresponding operations, and

**Key:** the values of built-in operators are the machine instruction sequences that carry out the corresponding operations, and The source illustrates the values of built-in operators are.

<details><summary>Brief (verbatim)</summary>

- the values of built-in operators are the machine instruction sequences that carry out the corresponding operations, and

</details>

<details><summary>Full source</summary>

the values of [[built-in]] operators [[are]] the machine instruction sequences that
carry out the corresponding operations, and

</details>

<!-- uri: book://sicp/ch1/sec1.1.3/p45 -->

## 1.1.3 · the values of other names are

> [!summary] Takeaway
> the values of other names are the objects associated with those names in the environment.

**Key:** the values of other names are the objects associated with those names in the environment. The source illustrates the values of other names are.

<details><summary>Brief (verbatim)</summary>

- the values of other names are the objects associated with those names in the environment.

</details>

<details><summary>Full source</summary>

the values of other names [[are]] the objects associated with those names in the
environment.

</details>

<!-- uri: book://sicp/ch1/sec1.1.3/p46 -->

## 1.1.3 · We may regard the second rule

> [!summary] Takeaway
> We may regard the second rule as a special case of the third one by stipulating that symbols such as + and * are also included in the global environment, and are associated with the sequences of machine instructions that are their “values.” The key point to notice is the role of the environment in determining the meaning of the symbols in expressions.

**Key:** We may regard the second rule as a special case of the third one by stipulating that symbols such as + and * are also included in the global environment, and are associated with the sequences of machine instructions that are their “values.” The key point to notice is the role of the environment in determining the meaning of the symbols in expressions. In an interactive language such as Lisp, it is meaningless to speak of the value of an expression such as (+ x 1) without specifying any information about the environment that would provide a meaning for the symbol x (or even for the symbol + ).

<details><summary>Brief (verbatim)</summary>

- We may regard the second rule as a special case of the third one by stipulating that symbols such as + and * are also included in the global environment, and are associated with the sequences of machine instructions that are their “values.” The key point to notice is the role of the environment in determining the meaning of the symbols in expressions.
- In an interactive language such as Lisp, it is meaningless to speak of the value of an expression such as (+ x 1) without specifying any information about the environment that would provide a meaning for the symbol x (or even for the symbol + ).

</details>

<details><summary>Full source</summary>

We may regard the second rule as a special case of the third [[one]] by stipulating
that symbols such as + and * [[are]] also included in the global
environment, and [[are]] associated with the sequences of machine instructions that
[[are]] their “values.”  The key point to notice is the role of the environment
in determining the meaning of the symbols in expressions.  In an interactive
language such as [[Lisp]], it is meaningless to speak of the value of an expression
such as (+ x 1) without specifying [[any]] information about the environment
that would provide a meaning for the symbol x (or [[even]] for the symbol + ).  As we shall see in Chapter 3 , the general notion of the
environment as providing a context in which evaluation takes place will play an
important role in our understanding of program execution.

</details>

<!-- uri: book://sicp/ch1/sec1.1.3/p47 -->

## 1.1.3 · Notice that the evaluation rule given

> [!summary] Takeaway
> Notice that the evaluation rule given above does not handle definitions.

**Key:** Notice that the evaluation rule given above does not handle definitions. For instance, evaluating (define x 3) does not apply define to two arguments, one of which is the value of the symbol x and the other of which is 3, since the purpose of the define is precisely to associate x with a value.

<details><summary>Brief (verbatim)</summary>

- Notice that the evaluation rule given above does not handle definitions.
- For instance, evaluating (define x 3) does not apply define to two arguments, one of which is the value of the symbol x and the other of which is 3, since the purpose of the define is precisely to associate x with a value.

</details>

<details><summary>Full source</summary>

Notice that the evaluation rule given above [[does]] not handle definitions.  For
instance, evaluating (define x 3) [[does]] not [[apply]] define to two
arguments, [[one]] of which is the value of the symbol x and the other of
which is 3, since the purpose of the define is precisely to associate x with a value.  (That is, (define x 3) is not a combination.)

</details>

<!-- uri: book://sicp/ch1/sec1.1.3/p48 -->

## 1.1.3 · Such exceptions to the general evaluation

> [!summary] Takeaway
> Such exceptions to the general evaluation rule are called special forms .

**Key:** Such exceptions to the general evaluation rule are called special forms . Define is the only example of a special form that we have seen so far, but we will meet others shortly.

<details><summary>Brief (verbatim)</summary>

- Such exceptions to the general evaluation rule are called special forms .
- Define is the only example of a special form that we have seen so far, but we will meet others shortly.

</details>

<details><summary>Full source</summary>

Such exceptions to the general evaluation rule [[are]] called special forms . Define is the only example of a special form that we have seen
so far, [[but]] we will meet others shortly.  Each special form has its own
evaluation rule. The various kinds of expressions (each with its associated
evaluation rule) constitute the syntax of the programming language.  In
comparison with most other programming languages, [[Lisp]] has a very simple
syntax; that is, the evaluation rule for expressions can be described by a
simple general rule together with specialized rules for a small number of
special forms. 11

</details>

<!-- uri: book://sicp/ch1/sec1.1.4/p49 -->

## 1.1.4 · We have identified in Lisp some

> [!summary] Takeaway
> We have identified in Lisp some of the elements that must appear in any powerful programming language:

**Key:** We have identified in Lisp some of the elements that must appear in any powerful programming language: The source illustrates we have identified in lisp some.

<details><summary>Brief (verbatim)</summary>

- We have identified in Lisp some of the elements that must appear in any powerful programming language:

</details>

<details><summary>Full source</summary>

We have identified in [[Lisp]] some of the elements that must appear in [[any]]
powerful programming language:

</details>

<!-- uri: book://sicp/ch1/sec1.1.4/p50 -->

## 1.1.4 · Numbers and arithmetic operations are primitive

> [!summary] Takeaway
> Numbers and arithmetic operations are primitive data and procedures.

**Key:** Numbers and arithmetic operations are primitive data and procedures. The source illustrates numbers and arithmetic operations are primitive.

<details><summary>Brief (verbatim)</summary>

- Numbers and arithmetic operations are primitive data and procedures.

</details>

<details><summary>Full source</summary>

Numbers and arithmetic operations [[are]] primitive data and [[procedures]].

</details>

<!-- uri: book://sicp/ch1/sec1.1.4/p51 -->

## 1.1.4 · Nesting of combinations provides a means

> [!summary] Takeaway
> Nesting of combinations provides a means of combining operations.

**Key:** Nesting of combinations provides a means of combining operations. The source illustrates nesting of combinations provides a means.

<details><summary>Brief (verbatim)</summary>

- Nesting of combinations provides a means of combining operations.

</details>

<details><summary>Full source</summary>

Nesting of combinations provides a means of combining operations.

</details>

<!-- uri: book://sicp/ch1/sec1.1.4/p52 -->

## 1.1.4 · Definitions that associate names with values

> [!summary] Takeaway
> Definitions that associate names with values provide a limited means of abstraction.

**Key:** Definitions that associate names with values provide a limited means of abstraction. The source illustrates definitions that associate names with values.

<details><summary>Brief (verbatim)</summary>

- Definitions that associate names with values provide a limited means of abstraction.

</details>

<details><summary>Full source</summary>

Definitions that associate names with values provide a limited means of
abstraction.

</details>

<!-- uri: book://sicp/ch1/sec1.1.4/p53 -->

## 1.1.4 · Now we will learn about procedure

> [!summary] Takeaway
> Now we will learn about procedure definitions , a much more powerful abstraction technique by which a compound operation can be given a name and then referred to as a unit.

**Key:** Now we will learn about procedure definitions , a much more powerful abstraction technique by which a compound operation can be given a name and then referred to as a unit. The source illustrates now we will learn about procedure.

<details><summary>Brief (verbatim)</summary>

- Now we will learn about procedure definitions , a much more powerful abstraction technique by which a compound operation can be given a name and then referred to as a unit.

</details>

<details><summary>Full source</summary>

Now we will learn about procedure definitions , a much more powerful
abstraction technique by which a [[compound]] operation can be given a name and
then referred to as a unit.

</details>

<!-- uri: book://sicp/ch1/sec1.1.4/p54 -->

## 1.1.4 · We begin by examining how to

> [!summary] Takeaway
> We begin by examining how to express the idea of “squaring.” We might say, “To square something, multiply it by itself.” This is expressed in our language as

**Key:** We begin by examining how to express the idea of “squaring.” We might say, “To square something, multiply it by itself.” This is expressed in our language as The source illustrates we begin by examining how to.

<details><summary>Brief (verbatim)</summary>

- We begin by examining how to express the idea of “squaring.” We might say, “To square something, multiply it by itself.” This is expressed in our language as

</details>

<details><summary>Full source</summary>

We begin by examining [[how]] to express the idea of “squaring.”  We might say,
“To square something, multiply it by itself.”  This is expressed in our
language as

</details>

<!-- uri: book://sicp/ch1/sec1.1.4/p55 -->

## 1.1.4 · (define (square x) (* x x))

> [!summary] Takeaway
> (define (square x) (* x x))

**Key:** (define (square x) (* x x)) The source illustrates (define (square x) (* x x)).

<details><summary>Brief (verbatim)</summary>

- (define (square x) (* x x))

</details>

<details><summary>Full source</summary>

(define (square x) (* x x))

</details>

```scheme
(define (square x) (* x x))
```

<!-- uri: book://sicp/ch1/sec1.1.4/p56 -->

## 1.1.4 · We can understand this in the

> [!summary] Takeaway
> We can understand this in the following way:

**Key:** We can understand this in the following way: The source illustrates we can understand this in the.

<details><summary>Brief (verbatim)</summary>

- We can understand this in the following way:

</details>

<details><summary>Full source</summary>

We can understand this in the following way:

</details>

<!-- uri: book://sicp/ch1/sec1.1.4/p57 -->

## 1.1.4 · (define (square x) (* x x))

> [!summary] Takeaway
> (define (square x) (* x x)) | | | | | | To square something, multiply it by itself.

**Key:** (define (square x) (* x x)) | | | | | | To square something, multiply it by itself. The source illustrates (define (square x) (* x x)).

<details><summary>Brief (verbatim)</summary>

- (define (square x) (* x x)) | | | | | | To square something, multiply it by itself.

</details>

<details><summary>Full source</summary>

(define (square x)    (*       x       x))
  |      |      |      |       |       |
 To square something, multiply it by itself.

</details>

```scheme
(define (square x)    (*       x       x))
  |      |      |      |       |       |
 To square something, multiply it by itself.
```

<!-- uri: book://sicp/ch1/sec1.1.4/p58 -->

## 1.1.4 · We have here a compound procedure

> [!summary] Takeaway
> We have here a compound procedure , which has been given the name square .

**Key:** We have here a compound procedure , which has been given the name square . The procedure represents the operation of multiplying something by itself.

<details><summary>Brief (verbatim)</summary>

- We have here a compound procedure , which has been given the name square .
- The procedure represents the operation of multiplying something by itself.

</details>

<details><summary>Full source</summary>

We have [[here]] a [[compound]] procedure , which has been given the name square .  The procedure represents the operation of multiplying something
by itself.  The thing to be multiplied is given a local name, x , which
plays the same role that a pronoun plays in natural language.  Evaluating the
definition creates this [[compound]] procedure and associates it with the name square . 12

</details>

<!-- uri: book://sicp/ch1/sec1.1.4/p59 -->

## 1.1.4 · The general form of a procedure

> [!summary] Takeaway
> The general form of a procedure definition is

**Key:** The general form of a procedure definition is The source illustrates the general form of a procedure.

<details><summary>Brief (verbatim)</summary>

- The general form of a procedure definition is

</details>

<details><summary>Full source</summary>

The general form of a procedure definition is

</details>

<!-- uri: book://sicp/ch1/sec1.1.4/p60 -->

## 1.1.4 · (define (⟨name⟩ ⟨formal parameters⟩) ⟨body⟩)

> [!summary] Takeaway
> (define (⟨name⟩ ⟨formal parameters⟩) ⟨body⟩)

**Key:** (define (⟨name⟩ ⟨formal parameters⟩) ⟨body⟩) The source illustrates (define (⟨name⟩ ⟨formal parameters⟩) ⟨body⟩).

<details><summary>Brief (verbatim)</summary>

- (define (⟨name⟩ ⟨formal parameters⟩) ⟨body⟩)

</details>

<details><summary>Full source</summary>

(define (⟨name⟩ ⟨formal parameters⟩) ⟨body⟩)

</details>

```scheme
(define (⟨name⟩ ⟨formal parameters⟩) ⟨body⟩)
```

<!-- uri: book://sicp/ch1/sec1.1.4/p61 -->

## 1.1.4 · The ⟨ name ⟩ is a

> [!summary] Takeaway
> The ⟨ name ⟩ is a symbol to be associated with the procedure definition in the environment.

**Key:** The ⟨ name ⟩ is a symbol to be associated with the procedure definition in the environment. 13 The ⟨ formal parameters ⟩ are the names used within the body of the procedure to refer to the corresponding arguments of the procedure.

<details><summary>Brief (verbatim)</summary>

- The ⟨ name ⟩ is a symbol to be associated with the procedure definition in the environment.
- 13 The ⟨ formal parameters ⟩ are the names used within the body of the procedure to refer to the corresponding arguments of the procedure.

</details>

<details><summary>Full source</summary>

The ⟨ name ⟩ is a symbol to be associated with the procedure definition in
the environment. 13 The ⟨ formal parameters ⟩ [[are]] the names used within the body of the procedure to refer to
the corresponding arguments of the procedure.  The ⟨ body ⟩ is an
expression that will yield the value of the procedure application when the
formal parameters [[are]] replaced by the actual arguments to which the procedure
is applied. 14 The ⟨ name ⟩ and
the ⟨ formal parameters ⟩ [[are]] grouped within parentheses, just as they
would be in an actual call to the procedure being defined.

</details>

<!-- uri: book://sicp/ch1/sec1.1.4/p62 -->

## 1.1.4 · Having defined square , we can

> [!summary] Takeaway
> Having defined square , we can now use it:

**Key:** Having defined square , we can now use it: The source illustrates having defined square , we can.

<details><summary>Brief (verbatim)</summary>

- Having defined square , we can now use it:

</details>

<details><summary>Full source</summary>

Having defined square , we can now [[use]] it:

</details>

<!-- uri: book://sicp/ch1/sec1.1.4/p63 -->

## 1.1.4 · (square 21) 441 (square (+ 2

> [!summary] Takeaway
> (square 21) 441 (square (+ 2 5)) 49 (square (square 3)) 81

**Key:** (square 21) 441 (square (+ 2 5)) 49 (square (square 3)) 81 The source illustrates (square 21) 441 (square (+ 2.

<details><summary>Brief (verbatim)</summary>

- (square 21) 441 (square (+ 2 5)) 49 (square (square 3)) 81

</details>

<details><summary>Full source</summary>

(square 21)
441

(square (+ 2 5))
49

(square (square 3))
81

</details>

```scheme
(square 21)
441

(square (+ 2 5))
49

(square (square 3))
81
```

<!-- uri: book://sicp/ch1/sec1.1.4/p64 -->

## 1.1.4 · We can also use square as

> [!summary] Takeaway
> We can also use square as a building block in defining other procedures.

**Key:** We can also use square as a building block in defining other procedures. For example, x 2 + y 2 can be expressed as

<details><summary>Brief (verbatim)</summary>

- We can also use square as a building block in defining other procedures.
- For example, x 2 + y 2 can be expressed as

</details>

<details><summary>Full source</summary>

We can also [[use]] square as a building block in defining other [[procedures]].
For example, x 2 + y 2 can be expressed as

</details>

<!-- uri: book://sicp/ch1/sec1.1.4/p65 -->

## 1.1.4 · (+ (square x) (square y))

> [!summary] Takeaway
> (+ (square x) (square y))

**Key:** (+ (square x) (square y)) The source illustrates (+ (square x) (square y)).

<details><summary>Brief (verbatim)</summary>

- (+ (square x) (square y))

</details>

<details><summary>Full source</summary>

(+ (square x) (square y))

</details>

```scheme
(+ (square x) (square y))
```

<!-- uri: book://sicp/ch1/sec1.1.4/p66 -->

## 1.1.4 · We can easily define a procedure

> [!summary] Takeaway
> We can easily define a procedure sum-of-squares that, given any two numbers as arguments, produces the sum of their squares:

**Key:** We can easily define a procedure sum-of-squares that, given any two numbers as arguments, produces the sum of their squares: The source illustrates we can easily define a procedure.

<details><summary>Brief (verbatim)</summary>

- We can easily define a procedure sum-of-squares that, given any two numbers as arguments, produces the sum of their squares:

</details>

<details><summary>Full source</summary>

We can easily define a procedure sum-of-squares that, given [[any]] two
numbers as arguments, produces the sum of their squares:

</details>

<!-- uri: book://sicp/ch1/sec1.1.4/p67 -->

## 1.1.4 · (define (sum-of-squares x y) (+ (square

> [!summary] Takeaway
> (define (sum-of-squares x y) (+ (square x) (square y))) (sum-of-squares 3 4) 25

**Key:** (define (sum-of-squares x y) (+ (square x) (square y))) (sum-of-squares 3 4) 25 The source illustrates (define (sum-of-squares x y) (+ (square.

<details><summary>Brief (verbatim)</summary>

- (define (sum-of-squares x y) (+ (square x) (square y))) (sum-of-squares 3 4) 25

</details>

<details><summary>Full source</summary>

(define (sum-of-squares x y)
  (+ (square x) (square y)))

(sum-of-squares 3 4)
25

</details>

```scheme
(define (sum-of-squares x y)
  (+ (square x) (square y)))

(sum-of-squares 3 4)
25
```

<!-- uri: book://sicp/ch1/sec1.1.4/p68 -->

## 1.1.4 · Now we can use sum-of-squares as

> [!summary] Takeaway
> Now we can use sum-of-squares as a building block in constructing further procedures:

**Key:** Now we can use sum-of-squares as a building block in constructing further procedures: The source illustrates now we can use sum-of-squares as.

<details><summary>Brief (verbatim)</summary>

- Now we can use sum-of-squares as a building block in constructing further procedures:

</details>

<details><summary>Full source</summary>

Now we can [[use]] sum-of-squares as a building block in constructing
further [[procedures]]:

</details>

<!-- uri: book://sicp/ch1/sec1.1.4/p69 -->

## 1.1.4 · (define (f a) (sum-of-squares (+ a

> [!summary] Takeaway
> (define (f a) (sum-of-squares (+ a 1) (* a 2))) (f 5) 136

**Key:** (define (f a) (sum-of-squares (+ a 1) (* a 2))) (f 5) 136 The source illustrates (define (f a) (sum-of-squares (+ a.

<details><summary>Brief (verbatim)</summary>

- (define (f a) (sum-of-squares (+ a 1) (* a 2))) (f 5) 136

</details>

<details><summary>Full source</summary>

(define (f a)
  (sum-of-squares (+ a 1) (* a 2)))

(f 5)
136

</details>

```scheme
(define (f a)
  (sum-of-squares (+ a 1) (* a 2)))

(f 5)
136
```

<!-- uri: book://sicp/ch1/sec1.1.4/p70 -->

## 1.1.4 · Compound procedures are used in exactly

> [!summary] Takeaway
> Compound procedures are used in exactly the same way as primitive procedures.

**Key:** Compound procedures are used in exactly the same way as primitive procedures. Indeed, one could not tell by looking at the definition of sum-of-squares given above whether square was built into the interpreter, like + and * , or defined as a compound procedure.

<details><summary>Brief (verbatim)</summary>

- Compound procedures are used in exactly the same way as primitive procedures.
- Indeed, one could not tell by looking at the definition of sum-of-squares given above whether square was built into the interpreter, like + and * , or defined as a compound procedure.

</details>

<details><summary>Full source</summary>

[[Compound]] [[procedures]] [[are]] used in exactly the same way as primitive [[procedures]].
[[Indeed]], [[one]] could not tell by looking at the definition of sum-of-squares given above whether square was built into the
interpreter, like + and * , or defined as a [[compound]] procedure.

</details>

<!-- uri: book://sicp/ch1/sec1.1.5/p71 -->

## 1.1.5 · To evaluate a combination whose operator

> [!summary] Takeaway
> To evaluate a combination whose operator names a compound procedure, the interpreter follows much the same process as for combinations whose operators name primitive procedures, which we described in 1.1.3 .

**Key:** To evaluate a combination whose operator names a compound procedure, the interpreter follows much the same process as for combinations whose operators name primitive procedures, which we described in 1.1.3 . That is, the interpreter evaluates the elements of the combination and applies the procedure (which is the value of the operator of the combination) to the arguments (which are the values of the operands of the combination).

<details><summary>Brief (verbatim)</summary>

- To evaluate a combination whose operator names a compound procedure, the interpreter follows much the same process as for combinations whose operators name primitive procedures, which we described in 1.1.3 .
- That is, the interpreter evaluates the elements of the combination and applies the procedure (which is the value of the operator of the combination) to the arguments (which are the values of the operands of the combination).

</details>

<details><summary>Full source</summary>

To [[evaluate]] a combination whose operator names a [[compound]] procedure, the
interpreter follows much the same process as for combinations whose operators
name primitive [[procedures]], which we described in 1.1.3 .  That is,
the interpreter evaluates the elements of the combination and applies the
procedure (which is the value of the operator of the combination) to the
arguments (which [[are]] the values of the operands of the combination).

</details>

<!-- uri: book://sicp/ch1/sec1.1.5/p72 -->

## 1.1.5 · We can assume that the mechanism

> [!summary] Takeaway
> We can assume that the mechanism for applying primitive procedures to arguments is built into the interpreter.

**Key:** We can assume that the mechanism for applying primitive procedures to arguments is built into the interpreter. For compound procedures, the application process is as follows:

<details><summary>Brief (verbatim)</summary>

- We can assume that the mechanism for applying primitive procedures to arguments is built into the interpreter.
- For compound procedures, the application process is as follows:

</details>

<details><summary>Full source</summary>

We can assume that the mechanism for applying primitive [[procedures]] to arguments
is built into the interpreter.  For [[compound]] [[procedures]], the application
process is as follows:

</details>

<!-- uri: book://sicp/ch1/sec1.1.5/p73 -->

## 1.1.5 · To apply a compound procedure to

> [!summary] Takeaway
> To apply a compound procedure to arguments, evaluate the body of the procedure with each formal parameter replaced by the corresponding argument.

**Key:** To apply a compound procedure to arguments, evaluate the body of the procedure with each formal parameter replaced by the corresponding argument. The source illustrates to apply a compound procedure to.

<details><summary>Brief (verbatim)</summary>

- To apply a compound procedure to arguments, evaluate the body of the procedure with each formal parameter replaced by the corresponding argument.

</details>

<details><summary>Full source</summary>

To [[apply]] a [[compound]] procedure to arguments, [[evaluate]] the body of the procedure
with each formal parameter replaced by the corresponding argument.

</details>

<!-- uri: book://sicp/ch1/sec1.1.5/p74 -->

## 1.1.5 · To illustrate this process, let’s evaluate

> [!summary] Takeaway
> To illustrate this process, let’s evaluate the combination

**Key:** To illustrate this process, let’s evaluate the combination The source illustrates to illustrate this process, let’s evaluate.

<details><summary>Brief (verbatim)</summary>

- To illustrate this process, let’s evaluate the combination

</details>

<details><summary>Full source</summary>

To illustrate this process, let’s [[evaluate]] the combination

</details>

<!-- uri: book://sicp/ch1/sec1.1.5/p75 -->

## 1.1.5 · (f 5)

> [!summary] Takeaway
> (f 5)

**Key:** (f 5) The source illustrates (f 5).

<details><summary>Brief (verbatim)</summary>

- (f 5)

</details>

<details><summary>Full source</summary>

(f 5)

</details>

```scheme
(f 5)
```

<!-- uri: book://sicp/ch1/sec1.1.5/p76 -->

## 1.1.5 · where f is the procedure defined

> [!summary] Takeaway
> where f is the procedure defined in 1.1.4 .

**Key:** where f is the procedure defined in 1.1.4 . We begin by retrieving the body of f :

<details><summary>Brief (verbatim)</summary>

- where f is the procedure defined in 1.1.4 .
- We begin by retrieving the body of f :

</details>

<details><summary>Full source</summary>

where f is the procedure defined in 1.1.4 .  We begin by
retrieving the body of f :

</details>

<!-- uri: book://sicp/ch1/sec1.1.5/p77 -->

## 1.1.5 · (sum-of-squares (+ a 1) (* a

> [!summary] Takeaway
> (sum-of-squares (+ a 1) (* a 2))

**Key:** (sum-of-squares (+ a 1) (* a 2)) The source illustrates (sum-of-squares (+ a 1) (* a.

<details><summary>Brief (verbatim)</summary>

- (sum-of-squares (+ a 1) (* a 2))

</details>

<details><summary>Full source</summary>

(sum-of-squares (+ a 1) (* a 2))

</details>

```scheme
(sum-of-squares (+ a 1) (* a 2))
```

<!-- uri: book://sicp/ch1/sec1.1.5/p78 -->

## 1.1.5 · Then we replace the formal parameter

> [!summary] Takeaway
> Then we replace the formal parameter a by the argument 5:

**Key:** Then we replace the formal parameter a by the argument 5: The source illustrates then we replace the formal parameter.

<details><summary>Brief (verbatim)</summary>

- Then we replace the formal parameter a by the argument 5:

</details>

<details><summary>Full source</summary>

Then we replace the formal parameter a by the argument 5:

</details>

<!-- uri: book://sicp/ch1/sec1.1.5/p79 -->

## 1.1.5 · (sum-of-squares (+ 5 1) (* 5

> [!summary] Takeaway
> (sum-of-squares (+ 5 1) (* 5 2))

**Key:** (sum-of-squares (+ 5 1) (* 5 2)) The source illustrates (sum-of-squares (+ 5 1) (* 5.

<details><summary>Brief (verbatim)</summary>

- (sum-of-squares (+ 5 1) (* 5 2))

</details>

<details><summary>Full source</summary>

(sum-of-squares (+ 5 1) (* 5 2))

</details>

```scheme
(sum-of-squares (+ 5 1) (* 5 2))
```

<!-- uri: book://sicp/ch1/sec1.1.5/p80 -->

## 1.1.5 · Thus the problem reduces to the

> [!summary] Takeaway
> Thus the problem reduces to the evaluation of a combination with two operands and an operator sum-of-squares .

**Key:** Thus the problem reduces to the evaluation of a combination with two operands and an operator sum-of-squares . Evaluating this combination involves three subproblems.

<details><summary>Brief (verbatim)</summary>

- Thus the problem reduces to the evaluation of a combination with two operands and an operator sum-of-squares .
- Evaluating this combination involves three subproblems.

</details>

<details><summary>Full source</summary>

Thus the problem reduces to the evaluation of a combination with two operands
and an operator sum-of-squares .  Evaluating this combination involves
three subproblems.  We must [[evaluate]] the operator to get the procedure to be
applied, and we must [[evaluate]] the operands to get the arguments.  Now (+
5 1) produces 6 and (* 5 2) produces 10, so we must [[apply]] the sum-of-squares procedure to 6 and 10.  These values [[are]] substituted for
the formal parameters x and y in the body of sum-of-squares , reducing the expression to

</details>

<!-- uri: book://sicp/ch1/sec1.1.5/p81 -->

## 1.1.5 · (+ (square 6) (square 10))

> [!summary] Takeaway
> (+ (square 6) (square 10))

**Key:** (+ (square 6) (square 10)) The source illustrates (+ (square 6) (square 10)).

<details><summary>Brief (verbatim)</summary>

- (+ (square 6) (square 10))

</details>

<details><summary>Full source</summary>

(+ (square 6) (square 10))

</details>

```scheme
(+ (square 6) (square 10))
```

<!-- uri: book://sicp/ch1/sec1.1.5/p82 -->

## 1.1.5 · If we use the definition of

> [!summary] Takeaway
> If we use the definition of square , this reduces to

**Key:** If we use the definition of square , this reduces to The source illustrates if we use the definition of.

<details><summary>Brief (verbatim)</summary>

- If we use the definition of square , this reduces to

</details>

<details><summary>Full source</summary>

If we [[use]] the definition of square , this reduces to

</details>

<!-- uri: book://sicp/ch1/sec1.1.5/p83 -->

## 1.1.5 · (+ (* 6 6) (* 10

> [!summary] Takeaway
> (+ (* 6 6) (* 10 10))

**Key:** (+ (* 6 6) (* 10 10)) The source illustrates (+ (* 6 6) (* 10.

<details><summary>Brief (verbatim)</summary>

- (+ (* 6 6) (* 10 10))

</details>

<details><summary>Full source</summary>

(+ (* 6 6) (* 10 10))

</details>

```scheme
(+ (* 6 6) (* 10 10))
```

<!-- uri: book://sicp/ch1/sec1.1.5/p84 -->

## 1.1.5 · which reduces by multiplication to

> [!summary] Takeaway
> which reduces by multiplication to

**Key:** which reduces by multiplication to The source illustrates which reduces by multiplication to.

<details><summary>Brief (verbatim)</summary>

- which reduces by multiplication to

</details>

<details><summary>Full source</summary>

which reduces by multiplication to

</details>

<!-- uri: book://sicp/ch1/sec1.1.5/p85 -->

## 1.1.5 · (+ 36 100)

> [!summary] Takeaway
> (+ 36 100)

**Key:** (+ 36 100) The source illustrates (+ 36 100).

<details><summary>Brief (verbatim)</summary>

- (+ 36 100)

</details>

<details><summary>Full source</summary>

(+ 36 100)

</details>

```scheme
(+ 36 100)
```

<!-- uri: book://sicp/ch1/sec1.1.5/p86 -->

## 1.1.5 · and finally to

> [!summary] Takeaway
> and finally to

**Key:** and finally to The source illustrates and finally to.

<details><summary>Brief (verbatim)</summary>

- and finally to

</details>

<details><summary>Full source</summary>

and finally to

</details>

<!-- uri: book://sicp/ch1/sec1.1.5/p87 -->

## 1.1.5 · 136

> [!summary] Takeaway
> 136

**Key:** 136 The source illustrates 136.

<details><summary>Brief (verbatim)</summary>

- 136

</details>

<details><summary>Full source</summary>

136

</details>

```
136
```

<!-- uri: book://sicp/ch1/sec1.1.5/p88 -->

## 1.1.5 · The process we have just described

> [!summary] Takeaway
> The process we have just described is called the substitution model for procedure application.

**Key:** The process we have just described is called the substitution model for procedure application. It can be taken as a model that determines the “meaning” of procedure application, insofar as the procedures in this chapter are concerned.

<details><summary>Brief (verbatim)</summary>

- The process we have just described is called the substitution model for procedure application.
- It can be taken as a model that determines the “meaning” of procedure application, insofar as the procedures in this chapter are concerned.

</details>

<details><summary>Full source</summary>

The process we have just described is called the substitution model for procedure application.  It can be taken as a model that determines the
“meaning” of procedure application, insofar as the [[procedures]] in this chapter
[[are]] concerned.  However, there [[are]] two points that should be stressed:

</details>

<!-- uri: book://sicp/ch1/sec1.1.5/p89 -->

## 1.1.5 · The purpose of the substitution is

> [!summary] Takeaway
> The purpose of the substitution is to help us think about procedure application, not to provide a description of how the interpreter really works.

**Key:** The purpose of the substitution is to help us think about procedure application, not to provide a description of how the interpreter really works. Typical interpreters do not evaluate procedure applications by manipulating the text of a procedure to substitute values for the formal parameters.

<details><summary>Brief (verbatim)</summary>

- The purpose of the substitution is to help us think about procedure application, not to provide a description of how the interpreter really works.
- Typical interpreters do not evaluate procedure applications by manipulating the text of a procedure to substitute values for the formal parameters.

</details>

<details><summary>Full source</summary>

The purpose of the substitution is to help us think about procedure
application, not to provide a description of [[how]] the interpreter really works.
Typical interpreters do not [[evaluate]] procedure applications by manipulating the
text of a procedure to substitute values for the formal parameters.  In
practice, the “substitution” is accomplished by using a local environment for
the formal parameters.  We will discuss this more fully in Chapter 3 and Chapter 4 when we examine the implementation of an interpreter in detail.

</details>

<!-- uri: book://sicp/ch1/sec1.1.5/p90 -->

## 1.1.5 · Over the course of this book

> [!summary] Takeaway
> Over the course of this book, we will present a sequence of increasingly elaborate models of how interpreters work, culminating with a complete implementation of an interpreter and compiler in Chapter 5 .

**Key:** Over the course of this book, we will present a sequence of increasingly elaborate models of how interpreters work, culminating with a complete implementation of an interpreter and compiler in Chapter 5 . The substitution model is only the first of these models—a way to get started thinking formally about the evaluation process.

<details><summary>Brief (verbatim)</summary>

- Over the course of this book, we will present a sequence of increasingly elaborate models of how interpreters work, culminating with a complete implementation of an interpreter and compiler in Chapter 5 .
- The substitution model is only the first of these models—a way to get started thinking formally about the evaluation process.

</details>

<details><summary>Full source</summary>

Over the course of this book, we will present a sequence of increasingly
elaborate models of [[how]] interpreters work, culminating with a complete
implementation of an interpreter and compiler in Chapter 5 .  The
substitution model is only the first of these models—a way to get started
thinking formally about the evaluation process.  In general, when modeling
phenomena in science and engineering, we begin with simplified, incomplete
models.  As we examine things in greater detail, these simple models become
inadequate and must be replaced by more refined models.  The substitution model
is no exception.  In particular, when we address in Chapter 3 the [[use]] of
[[procedures]] with “mutable data,” we will see that the substitution model
breaks down and must be replaced by a more complicated model of procedure
application. 15

</details>

<!-- uri: book://sicp/ch1/sec1.1.5/p91 -->

## 1.1.5 · According to the description of evaluation

> [!summary] Takeaway
> According to the description of evaluation given in 1.1.3 , the interpreter first evaluates the operator and operands and then applies the resulting procedure to the resulting arguments.

**Key:** According to the description of evaluation given in 1.1.3 , the interpreter first evaluates the operator and operands and then applies the resulting procedure to the resulting arguments. This is not the only way to perform evaluation.

<details><summary>Brief (verbatim)</summary>

- According to the description of evaluation given in 1.1.3 , the interpreter first evaluates the operator and operands and then applies the resulting procedure to the resulting arguments.
- This is not the only way to perform evaluation.

</details>

<details><summary>Full source</summary>

[[According]] to the description of evaluation given in 1.1.3 , the
interpreter first evaluates the operator and operands and then applies the
resulting procedure to the resulting arguments.  This is not the only way to
perform evaluation.  An alternative evaluation model would not [[evaluate]] the
operands until their values were needed.  [[Instead]] it would first substitute
operand expressions for parameters until it obtained an expression involving
only primitive operators, and would then perform the evaluation.  If we used
this method, the evaluation of (f 5) would proceed [[according]] to the
sequence of expansions

</details>

<!-- uri: book://sicp/ch1/sec1.1.5/p92 -->

## 1.1.5 · (sum-of-squares (+ 5 1) (* 5

> [!summary] Takeaway
> (sum-of-squares (+ 5 1) (* 5 2)) (+ (square (+ 5 1)) (square (* 5 2))) (+ (* (+ 5 1) (+ 5 1)) (* (* 5 2) (* 5 2)))

**Key:** (sum-of-squares (+ 5 1) (* 5 2)) (+ (square (+ 5 1)) (square (* 5 2))) (+ (* (+ 5 1) (+ 5 1)) (* (* 5 2) (* 5 2))) The source illustrates (sum-of-squares (+ 5 1) (* 5.

<details><summary>Brief (verbatim)</summary>

- (sum-of-squares (+ 5 1) (* 5 2)) (+ (square (+ 5 1)) (square (* 5 2))) (+ (* (+ 5 1) (+ 5 1)) (* (* 5 2) (* 5 2)))

</details>

<details><summary>Full source</summary>

(sum-of-squares (+ 5 1) (* 5 2))

(+ (square (+ 5 1)) 
   (square (* 5 2)))

(+ (* (+ 5 1) (+ 5 1)) 
   (* (* 5 2) (* 5 2)))

</details>

```scheme
(sum-of-squares (+ 5 1) (* 5 2))

(+ (square (+ 5 1)) 
   (square (* 5 2)))

(+ (* (+ 5 1) (+ 5 1)) 
   (* (* 5 2) (* 5 2)))
```

<!-- uri: book://sicp/ch1/sec1.1.5/p93 -->

## 1.1.5 · followed by the reductions

> [!summary] Takeaway
> followed by the reductions

**Key:** followed by the reductions The source illustrates followed by the reductions.

<details><summary>Brief (verbatim)</summary>

- followed by the reductions

</details>

<details><summary>Full source</summary>

followed by the reductions

</details>

<!-- uri: book://sicp/ch1/sec1.1.5/p94 -->

## 1.1.5 · (+ (* 6 6) (* 10

> [!summary] Takeaway
> (+ (* 6 6) (* 10 10)) (+ 36 100) 136

**Key:** (+ (* 6 6) (* 10 10)) (+ 36 100) 136 The source illustrates (+ (* 6 6) (* 10.

<details><summary>Brief (verbatim)</summary>

- (+ (* 6 6) (* 10 10)) (+ 36 100) 136

</details>

<details><summary>Full source</summary>

(+ (* 6 6) 
   (* 10 10))

(+ 36 100)

136

</details>

```scheme
(+ (* 6 6) 
   (* 10 10))

(+ 36 100)

136
```

<!-- uri: book://sicp/ch1/sec1.1.5/p95 -->

## 1.1.5 · This gives the same answer as

> [!summary] Takeaway
> This gives the same answer as our previous evaluation model, but the process is different.

**Key:** This gives the same answer as our previous evaluation model, but the process is different. In particular, the evaluations of (+ 5 1) and (* 5 2) are each performed twice here, corresponding to the reduction of the expression (* x x) with x replaced respectively by (+ 5 1) and (* 5 2) .

<details><summary>Brief (verbatim)</summary>

- This gives the same answer as our previous evaluation model, but the process is different.
- In particular, the evaluations of (+ 5 1) and (* 5 2) are each performed twice here, corresponding to the reduction of the expression (* x x) with x replaced respectively by (+ 5 1) and (* 5 2) .

</details>

<details><summary>Full source</summary>

This gives the same answer as our previous evaluation model, [[but]] the process is
different.  In particular, the evaluations of (+ 5 1) and (* 5 2) [[are]] each performed twice [[here]], corresponding to the reduction of the expression (* x x) with x replaced respectively by (+ 5 1) and (* 5 2) .

</details>

<!-- uri: book://sicp/ch1/sec1.1.5/p96 -->

## 1.1.5 · This alternative “fully expand and then

> [!summary] Takeaway
> This alternative “fully expand and then reduce” evaluation method is known as normal-order evaluation , in contrast to the “evaluate the arguments and then apply” method that the interpreter actually uses, which is called applicative-order evaluation .

**Key:** This alternative “fully expand and then reduce” evaluation method is known as normal-order evaluation , in contrast to the “evaluate the arguments and then apply” method that the interpreter actually uses, which is called applicative-order evaluation . It can be shown that, for procedure applications that can be modeled using substitution (including all the procedures in the first two chapters of this book) and that yield legitimate values, normal-order and applicative-order evaluation produce the same value.

<details><summary>Brief (verbatim)</summary>

- This alternative “fully expand and then reduce” evaluation method is known as normal-order evaluation , in contrast to the “evaluate the arguments and then apply” method that the interpreter actually uses, which is called applicative-order evaluation .
- It can be shown that, for procedure applications that can be modeled using substitution (including all the procedures in the first two chapters of this book) and that yield legitimate values, normal-order and applicative-order evaluation produce the same value.

</details>

<details><summary>Full source</summary>

This alternative “fully expand and then reduce” evaluation method is known as [[normal-order]] evaluation , in contrast to the “[[evaluate]] the arguments
and then [[apply]]” method that the interpreter actually uses, which is called [[applicative-order]] evaluation .  It can be shown that, for procedure
applications that can be modeled using substitution (including all the
[[procedures]] in the first two chapters of this book) and that yield legitimate
values, [[normal-order]] and [[applicative-order]] evaluation produce the same value.
(See Exercise 1.5 for an instance of an “illegitimate” value where
[[normal-order]] and [[applicative-order]] evaluation do not give the same result.)

</details>

<!-- uri: book://sicp/ch1/sec1.1.5/p97 -->

## 1.1.5 · Lisp uses applicative-order evaluation, partly because

> [!summary] Takeaway
> Lisp uses applicative-order evaluation, partly because of the additional efficiency obtained from avoiding multiple evaluations of expressions such as those illustrated with (+ 5 1) and (* 5 2) above and, more significantly, because normal-order evaluation becomes much more complicated to deal with when we leave the realm of procedures that can be modeled by substitution.

**Key:** Lisp uses applicative-order evaluation, partly because of the additional efficiency obtained from avoiding multiple evaluations of expressions such as those illustrated with (+ 5 1) and (* 5 2) above and, more significantly, because normal-order evaluation becomes much more complicated to deal with when we leave the realm of procedures that can be modeled by substitution. On the other hand, normal-order evaluation can be an extremely valuable tool, and we will investigate some of its implications in Chapter 3 and Chapter 4 .

<details><summary>Brief (verbatim)</summary>

- Lisp uses applicative-order evaluation, partly because of the additional efficiency obtained from avoiding multiple evaluations of expressions such as those illustrated with (+ 5 1) and (* 5 2) above and, more significantly, because normal-order evaluation becomes much more complicated to deal with when we leave the realm of procedures that can be modeled by substitution.
- On the other hand, normal-order evaluation can be an extremely valuable tool, and we will investigate some of its implications in Chapter 3 and Chapter 4 .

</details>

<details><summary>Full source</summary>

[[Lisp]] uses [[applicative-order]] evaluation, partly because of the additional
efficiency obtained from avoiding multiple evaluations of expressions such as
those illustrated with (+ 5 1) and (* 5 2) above and, more
significantly, because [[normal-order]] evaluation becomes much more complicated to
deal with when we leave the realm of [[procedures]] that can be modeled by
substitution.  On the other hand, [[normal-order]] evaluation can be an extremely
valuable tool, and we will investigate some of its implications in Chapter 3 and Chapter 4 . 16

</details>

<!-- uri: book://sicp/ch1/sec1.1.6/p98 -->

## 1.1.6 · The expressive power of the class

> [!summary] Takeaway
> The expressive power of the class of procedures that we can define at this point is very limited, because we have no way to make tests and to perform different operations depending on the result of a test.

**Key:** The expressive power of the class of procedures that we can define at this point is very limited, because we have no way to make tests and to perform different operations depending on the result of a test. For instance, we cannot define a procedure that computes the absolute value of a number by testing whether the number is positive, negative, or zero and taking different actions in the different cases according to the rule

<details><summary>Brief (verbatim)</summary>

- The expressive power of the class of procedures that we can define at this point is very limited, because we have no way to make tests and to perform different operations depending on the result of a test.
- For instance, we cannot define a procedure that computes the absolute value of a number by testing whether the number is positive, negative, or zero and taking different actions in the different cases according to the rule

</details>

<details><summary>Full source</summary>

The expressive power of the class of [[procedures]] that we can define at this
point is very limited, because we have no way to make tests and to perform
different operations depending on the result of a test.  For instance, we
cannot define a procedure that computes the absolute value of a number by
testing whether the number is positive, negative, or zero and taking different
actions in the different cases [[according]] to the rule

</details>

<!-- uri: book://sicp/ch1/sec1.1.6/p99 -->

## 1.1.6 · (define (abs x) (cond ((> x

> [!summary] Takeaway
> (define (abs x) (cond ((> x 0) x) ((= x 0) 0) ((< x 0) (- x))))

**Key:** (define (abs x) (cond ((> x 0) x) ((= x 0) 0) ((< x 0) (- x)))) The source illustrates (define (abs x) (cond ((> x.

<details><summary>Brief (verbatim)</summary>

- (define (abs x) (cond ((> x 0) x) ((= x 0) 0) ((< x 0) (- x))))

</details>

<details><summary>Full source</summary>

(define ([[abs]] x)
  (cond ((> x 0) x)
        ((= x 0) 0)
        ((< x 0) (- x))))

</details>

```scheme
(define (abs x)
  (cond ((> x 0) x)
        ((= x 0) 0)
        ((< x 0) (- x))))
```

<!-- uri: book://sicp/ch1/sec1.1.6/p100 -->

## 1.1.6 · The general form of a conditional

> [!summary] Takeaway
> The general form of a conditional expression is

**Key:** The general form of a conditional expression is The source illustrates the general form of a conditional.

<details><summary>Brief (verbatim)</summary>

- The general form of a conditional expression is

</details>

<details><summary>Full source</summary>

The general form of a conditional expression is

</details>

<!-- uri: book://sicp/ch1/sec1.1.6/p101 -->

## 1.1.6 · (cond (⟨p₁⟩ ⟨e₁⟩) (⟨p₂⟩ ⟨e₂⟩) …

> [!summary] Takeaway
> (cond (⟨p₁⟩ ⟨e₁⟩) (⟨p₂⟩ ⟨e₂⟩) … (⟨pₙ⟩ ⟨eₙ⟩))

**Key:** (cond (⟨p₁⟩ ⟨e₁⟩) (⟨p₂⟩ ⟨e₂⟩) … (⟨pₙ⟩ ⟨eₙ⟩)) The source illustrates (cond (⟨p₁⟩ ⟨e₁⟩) (⟨p₂⟩ ⟨e₂⟩) ….

<details><summary>Brief (verbatim)</summary>

- (cond (⟨p₁⟩ ⟨e₁⟩) (⟨p₂⟩ ⟨e₂⟩) … (⟨pₙ⟩ ⟨eₙ⟩))

</details>

<details><summary>Full source</summary>

(cond (⟨p₁⟩ ⟨e₁⟩)
      (⟨p₂⟩ ⟨e₂⟩)
      …
      (⟨pₙ⟩ ⟨eₙ⟩))

</details>

```scheme
(cond (⟨p₁⟩ ⟨e₁⟩)
      (⟨p₂⟩ ⟨e₂⟩)
      …
      (⟨pₙ⟩ ⟨eₙ⟩))
```

<!-- uri: book://sicp/ch1/sec1.1.6/p102 -->

## 1.1.6 · consisting of the symbol cond followed

> [!summary] Takeaway
> consisting of the symbol cond followed by parenthesized pairs of expressions

**Key:** consisting of the symbol cond followed by parenthesized pairs of expressions The source illustrates consisting of the symbol cond followed.

<details><summary>Brief (verbatim)</summary>

- consisting of the symbol cond followed by parenthesized pairs of expressions

</details>

<details><summary>Full source</summary>

consisting of the symbol cond followed by parenthesized pairs of
expressions

</details>

<!-- uri: book://sicp/ch1/sec1.1.6/p103 -->

## 1.1.6 · (⟨p⟩ ⟨e⟩)

> [!summary] Takeaway
> (⟨p⟩ ⟨e⟩)

**Key:** (⟨p⟩ ⟨e⟩) The source illustrates (⟨p⟩ ⟨e⟩).

<details><summary>Brief (verbatim)</summary>

- (⟨p⟩ ⟨e⟩)

</details>

<details><summary>Full source</summary>

(⟨p⟩ ⟨e⟩)

</details>

```scheme
(⟨p⟩ ⟨e⟩)
```

<!-- uri: book://sicp/ch1/sec1.1.6/p104 -->

## 1.1.6 · called clauses

> [!summary] Takeaway
> called clauses .

**Key:** called clauses . The first expression in each pair is a predicate —that is, an expression whose value is interpreted as either true or false.

<details><summary>Brief (verbatim)</summary>

- called clauses .
- The first expression in each pair is a predicate —that is, an expression whose value is interpreted as either true or false.

</details>

<details><summary>Full source</summary>

called clauses . The first expression in each pair is a predicate —that is, an expression whose value is [[interpreted]] as
either true or false. 17

</details>

<!-- uri: book://sicp/ch1/sec1.1.6/p105 -->

## 1.1.6 · Conditional expressions are evaluated as follows

> [!summary] Takeaway
> Conditional expressions are evaluated as follows.

**Key:** Conditional expressions are evaluated as follows. The predicate ⟨ p 1 ⟩ is evaluated first.

<details><summary>Brief (verbatim)</summary>

- Conditional expressions are evaluated as follows.
- The predicate ⟨ p 1 ⟩ is evaluated first.

</details>

<details><summary>Full source</summary>

Conditional expressions [[are]] evaluated as follows.  The predicate ⟨ p 1 ⟩ is
evaluated first.  If its value is false, then ⟨ p 2 ⟩ is evaluated.  If ⟨ p 2 ⟩ ’s value is also false, then ⟨ p 3 ⟩ is evaluated.  This process
continues until a predicate is found whose value is true, in which case the
interpreter returns the value of the corresponding consequent expression ⟨ e ⟩ of the clause as the value of the conditional expression.
If none of the ⟨ p ⟩ ’s is found to be true, the value of the cond is
undefined.

</details>

<!-- uri: book://sicp/ch1/sec1.1.6/p106 -->

## 1.1.6 · The word predicate is used for

> [!summary] Takeaway
> The word predicate is used for procedures that return true or false, as well as for expressions that evaluate to true or false.

**Key:** The word predicate is used for procedures that return true or false, as well as for expressions that evaluate to true or false. The absolute-value procedure abs makes use of the primitive predicates > , < , and = .

<details><summary>Brief (verbatim)</summary>

- The word predicate is used for procedures that return true or false, as well as for expressions that evaluate to true or false.
- The absolute-value procedure abs makes use of the primitive predicates > , < , and = .

</details>

<details><summary>Full source</summary>

The word predicate is used for [[procedures]] that return true or false,
as well as for expressions that [[evaluate]] to true or false.  The [[absolute-value]]
procedure [[abs]] makes [[use]] of the primitive predicates > , < ,
and = . 18 These take two numbers as arguments and test whether the first
number is, respectively, greater than, less than, or equal to the second
number, returning true or false accordingly.

</details>

<!-- uri: book://sicp/ch1/sec1.1.6/p107 -->

## 1.1.6 · Another way to write the absolute-value

> [!summary] Takeaway
> Another way to write the absolute-value procedure is

**Key:** Another way to write the absolute-value procedure is The source illustrates another way to write the absolute-value.

<details><summary>Brief (verbatim)</summary>

- Another way to write the absolute-value procedure is

</details>

<details><summary>Full source</summary>

[[Another]] way to write the [[absolute-value]] procedure is

</details>

<!-- uri: book://sicp/ch1/sec1.1.6/p108 -->

## 1.1.6 · (define (abs x) (cond ((< x

> [!summary] Takeaway
> (define (abs x) (cond ((< x 0) (- x)) (else x)))

**Key:** (define (abs x) (cond ((< x 0) (- x)) (else x))) The source illustrates (define (abs x) (cond ((< x.

<details><summary>Brief (verbatim)</summary>

- (define (abs x) (cond ((< x 0) (- x)) (else x)))

</details>

<details><summary>Full source</summary>

(define ([[abs]] x)
  (cond ((< x 0) (- x))
        ([[else]] x)))

</details>

```scheme
(define (abs x)
  (cond ((< x 0) (- x))
        (else x)))
```

<!-- uri: book://sicp/ch1/sec1.1.6/p109 -->

## 1.1.6 · which could be expressed in English

> [!summary] Takeaway
> which could be expressed in English as “If x is less than zero return − x ; otherwise return x .” Else is a special symbol that can be used in place of the ⟨ p ⟩ in the final clause of a cond .

**Key:** which could be expressed in English as “If x is less than zero return − x ; otherwise return x .” Else is a special symbol that can be used in place of the ⟨ p ⟩ in the final clause of a cond . This causes the cond to return as its value the value of the corresponding ⟨ e ⟩ whenever all previous clauses have been bypassed.

<details><summary>Brief (verbatim)</summary>

- which could be expressed in English as “If x is less than zero return − x ; otherwise return x .” Else is a special symbol that can be used in place of the ⟨ p ⟩ in the final clause of a cond .
- This causes the cond to return as its value the value of the corresponding ⟨ e ⟩ whenever all previous clauses have been bypassed.

</details>

<details><summary>Full source</summary>

which could be expressed in [[English]] as “If x is less than zero return − x ; otherwise return x .” [[Else]] is a special symbol that can be
used in place of the ⟨ p ⟩ in the final clause of a cond .  This
causes the cond to return as its value the value of the corresponding ⟨ e ⟩ whenever all previous clauses have been bypassed.  In fact, [[any]]
expression that always evaluates to a true value could be used as the ⟨ p ⟩ [[here]].

</details>

<!-- uri: book://sicp/ch1/sec1.1.6/p110 -->

## 1.1.6 · Here is yet another way to

> [!summary] Takeaway
> Here is yet another way to write the absolute-value procedure:

**Key:** Here is yet another way to write the absolute-value procedure: The source illustrates here is yet another way to.

<details><summary>Brief (verbatim)</summary>

- Here is yet another way to write the absolute-value procedure:

</details>

<details><summary>Full source</summary>

[[Here]] is yet [[another]] way to write the [[absolute-value]] procedure:

</details>

<!-- uri: book://sicp/ch1/sec1.1.6/p111 -->

## 1.1.6 · (define (abs x) (if (< x

> [!summary] Takeaway
> (define (abs x) (if (< x 0) (- x) x))

**Key:** (define (abs x) (if (< x 0) (- x) x)) The source illustrates (define (abs x) (if (< x.

<details><summary>Brief (verbatim)</summary>

- (define (abs x) (if (< x 0) (- x) x))

</details>

<details><summary>Full source</summary>

(define ([[abs]] x)
  (if (< x 0)
      (- x)
      x))

</details>

```scheme
(define (abs x)
  (if (< x 0)
      (- x)
      x))
```

<!-- uri: book://sicp/ch1/sec1.1.6/p112 -->

## 1.1.6 · This uses the special form if

> [!summary] Takeaway
> This uses the special form if , a restricted type of conditional that can be used when there are precisely two cases in the case analysis.

**Key:** This uses the special form if , a restricted type of conditional that can be used when there are precisely two cases in the case analysis. The general form of an if expression is

<details><summary>Brief (verbatim)</summary>

- This uses the special form if , a restricted type of conditional that can be used when there are precisely two cases in the case analysis.
- The general form of an if expression is

</details>

<details><summary>Full source</summary>

This uses the special form if , a restricted type of conditional that can
be used when there [[are]] precisely two cases in the case analysis.  The general
form of an if expression is

</details>

<!-- uri: book://sicp/ch1/sec1.1.6/p113 -->

## 1.1.6 · (if ⟨predicate⟩ ⟨consequent⟩ ⟨alternative⟩)

> [!summary] Takeaway
> (if ⟨predicate⟩ ⟨consequent⟩ ⟨alternative⟩)

**Key:** (if ⟨predicate⟩ ⟨consequent⟩ ⟨alternative⟩) The source illustrates (if ⟨predicate⟩ ⟨consequent⟩ ⟨alternative⟩).

<details><summary>Brief (verbatim)</summary>

- (if ⟨predicate⟩ ⟨consequent⟩ ⟨alternative⟩)

</details>

<details><summary>Full source</summary>

(if ⟨predicate⟩ ⟨consequent⟩ ⟨alternative⟩)

</details>

```scheme
(if ⟨predicate⟩ ⟨consequent⟩ ⟨alternative⟩)
```

<!-- uri: book://sicp/ch1/sec1.1.6/p114 -->

## 1.1.6 · To evaluate an if expression, the

> [!summary] Takeaway
> To evaluate an if expression, the interpreter starts by evaluating the ⟨ predicate ⟩ part of the expression.

**Key:** To evaluate an if expression, the interpreter starts by evaluating the ⟨ predicate ⟩ part of the expression. If the ⟨ predicate ⟩ evaluates to a true value, the interpreter then evaluates the ⟨ consequent ⟩ and returns its value.

<details><summary>Brief (verbatim)</summary>

- To evaluate an if expression, the interpreter starts by evaluating the ⟨ predicate ⟩ part of the expression.
- If the ⟨ predicate ⟩ evaluates to a true value, the interpreter then evaluates the ⟨ consequent ⟩ and returns its value.

</details>

<details><summary>Full source</summary>

To [[evaluate]] an if expression, the interpreter starts by evaluating the ⟨ predicate ⟩ part of the expression.  If the ⟨ predicate ⟩ evaluates
to a true value, the interpreter then evaluates the ⟨ consequent ⟩ and
returns its value.  Otherwise it evaluates the ⟨ alternative ⟩ and returns
its value. 19

</details>

<!-- uri: book://sicp/ch1/sec1.1.6/p115 -->

## 1.1.6 · In addition to primitive predicates such

> [!summary] Takeaway
> In addition to primitive predicates such as < , = , and > , there are logical composition operations, which enable us to construct compound predicates.

**Key:** In addition to primitive predicates such as < , = , and > , there are logical composition operations, which enable us to construct compound predicates. The three most frequently used are these:

<details><summary>Brief (verbatim)</summary>

- In addition to primitive predicates such as < , = , and > , there are logical composition operations, which enable us to construct compound predicates.
- The three most frequently used are these:

</details>

<details><summary>Full source</summary>

In addition to primitive predicates such as < , = , and > ,
there [[are]] logical composition operations, which enable us to construct [[compound]]
predicates.  The three most frequently used [[are]] these:

</details>

<!-- uri: book://sicp/ch1/sec1.1.6/p116 -->

## 1.1.6 · (and ⟨ e₁ ⟩ … ⟨

> [!summary] Takeaway
> (and ⟨ e₁ ⟩ … ⟨ eₙ ⟩) The interpreter evaluates the expressions ⟨ e ⟩ one at a time, in left-to-right order.

**Key:** (and ⟨ e₁ ⟩ … ⟨ eₙ ⟩) The interpreter evaluates the expressions ⟨ e ⟩ one at a time, in left-to-right order. If any ⟨ e ⟩ evaluates to false, the value of the and expression is false, and the rest of the ⟨ e ⟩ ’s are not evaluated.

<details><summary>Brief (verbatim)</summary>

- (and ⟨ e₁ ⟩ … ⟨ eₙ ⟩) The interpreter evaluates the expressions ⟨ e ⟩ one at a time, in left-to-right order.
- If any ⟨ e ⟩ evaluates to false, the value of the and expression is false, and the rest of the ⟨ e ⟩ ’s are not evaluated.

</details>

<details><summary>Full source</summary>

(and ⟨ e₁ ⟩ … ⟨ eₙ ⟩) The interpreter evaluates the expressions ⟨ e ⟩ [[one]] at a time, in
left-to-right order.  If [[any]] ⟨ e ⟩ evaluates to false, the value of the and expression is false, and the rest of the ⟨ e ⟩ ’s [[are]] not
evaluated.  If all ⟨ e ⟩ ’s [[evaluate]] to true values, the value of the and expression is the value of the last [[one]].

</details>

<!-- uri: book://sicp/ch1/sec1.1.6/p117 -->

## 1.1.6 · (or ⟨ e₁ ⟩ … ⟨

> [!summary] Takeaway
> (or ⟨ e₁ ⟩ … ⟨ eₙ ⟩) The interpreter evaluates the expressions ⟨ e ⟩ one at a time, in left-to-right order.

**Key:** (or ⟨ e₁ ⟩ … ⟨ eₙ ⟩) The interpreter evaluates the expressions ⟨ e ⟩ one at a time, in left-to-right order. If any ⟨ e ⟩ evaluates to a true value, that value is returned as the value of the or expression, and the rest of the ⟨ e ⟩ ’s are not evaluated.

<details><summary>Brief (verbatim)</summary>

- (or ⟨ e₁ ⟩ … ⟨ eₙ ⟩) The interpreter evaluates the expressions ⟨ e ⟩ one at a time, in left-to-right order.
- If any ⟨ e ⟩ evaluates to a true value, that value is returned as the value of the or expression, and the rest of the ⟨ e ⟩ ’s are not evaluated.

</details>

<details><summary>Full source</summary>

(or ⟨ e₁ ⟩ … ⟨ eₙ ⟩) The interpreter evaluates the expressions ⟨ e ⟩ [[one]] at a time, in
left-to-right order.  If [[any]] ⟨ e ⟩ evaluates to a true value, that value is
returned as the value of the or expression, and the rest of the ⟨ e ⟩ ’s [[are]] not evaluated.  If all ⟨ e ⟩ ’s [[evaluate]] to false, the value
of the or expression is false.

</details>

<!-- uri: book://sicp/ch1/sec1.1.6/p118 -->

## 1.1.6 · (not ⟨ e ⟩) The value

> [!summary] Takeaway
> (not ⟨ e ⟩) The value of a not expression is true when the expression ⟨ e ⟩ evaluates to false, and false otherwise.

**Key:** (not ⟨ e ⟩) The value of a not expression is true when the expression ⟨ e ⟩ evaluates to false, and false otherwise. The source illustrates (not ⟨ e ⟩) the value.

<details><summary>Brief (verbatim)</summary>

- (not ⟨ e ⟩) The value of a not expression is true when the expression ⟨ e ⟩ evaluates to false, and false otherwise.

</details>

<details><summary>Full source</summary>

(not ⟨ e ⟩) The value of a not expression is true when the expression ⟨ e ⟩ evaluates to false, and false otherwise.

</details>

<!-- uri: book://sicp/ch1/sec1.1.6/p119 -->

## 1.1.6 · Notice that and and or are

> [!summary] Takeaway
> Notice that and and or are special forms, not procedures, because the subexpressions are not necessarily all evaluated.

**Key:** Notice that and and or are special forms, not procedures, because the subexpressions are not necessarily all evaluated. Not is an ordinary procedure.

<details><summary>Brief (verbatim)</summary>

- Notice that and and or are special forms, not procedures, because the subexpressions are not necessarily all evaluated.
- Not is an ordinary procedure.

</details>

<details><summary>Full source</summary>

Notice that and and or [[are]] special forms, not [[procedures]], because
the subexpressions [[are]] not necessarily all evaluated. Not is an
ordinary procedure.

</details>

<!-- uri: book://sicp/ch1/sec1.1.6/p120 -->

## 1.1.6 · As an example of how these

> [!summary] Takeaway
> As an example of how these are used, the condition that a number x be in the range 5 < x < 10 may be expressed as

**Key:** As an example of how these are used, the condition that a number x be in the range 5 < x < 10 may be expressed as The source illustrates as an example of how these.

<details><summary>Brief (verbatim)</summary>

- As an example of how these are used, the condition that a number x be in the range 5 < x < 10 may be expressed as

</details>

<details><summary>Full source</summary>

As an example of [[how]] these [[are]] used, the condition that a number x be in
the range 5 < x < 10 may be expressed as

</details>

<!-- uri: book://sicp/ch1/sec1.1.6/p121 -->

## 1.1.6 · (and (> x 5) (< x

> [!summary] Takeaway
> (and (> x 5) (< x 10))

**Key:** (and (> x 5) (< x 10)) The source illustrates (and (> x 5) (< x.

<details><summary>Brief (verbatim)</summary>

- (and (> x 5) (< x 10))

</details>

<details><summary>Full source</summary>

(and (> x 5) (< x 10))

</details>

```scheme
(and (> x 5) (< x 10))
```

<!-- uri: book://sicp/ch1/sec1.1.6/p122 -->

## 1.1.6 · As another example, we can define

> [!summary] Takeaway
> As another example, we can define a predicate to test whether one number is greater than or equal to another as

**Key:** As another example, we can define a predicate to test whether one number is greater than or equal to another as The source illustrates as another example, we can define.

<details><summary>Brief (verbatim)</summary>

- As another example, we can define a predicate to test whether one number is greater than or equal to another as

</details>

<details><summary>Full source</summary>

As [[another]] example, we can define a predicate to test whether [[one]] number is
greater than or equal to [[another]] as

</details>

<!-- uri: book://sicp/ch1/sec1.1.6/p123 -->

## 1.1.6 · (define (>= x y) (or (>

> [!summary] Takeaway
> (define (>= x y) (or (> x y) (= x y)))

**Key:** (define (>= x y) (or (> x y) (= x y))) The source illustrates (define (>= x y) (or (>.

<details><summary>Brief (verbatim)</summary>

- (define (>= x y) (or (> x y) (= x y)))

</details>

<details><summary>Full source</summary>

(define (>= x y) 
  (or (> x y) (= x y)))

</details>

```scheme
(define (>= x y) 
  (or (> x y) (= x y)))
```

<!-- uri: book://sicp/ch1/sec1.1.6/p124 -->

## 1.1.6 · or alternatively as

> [!summary] Takeaway
> or alternatively as

**Key:** or alternatively as The source illustrates or alternatively as.

<details><summary>Brief (verbatim)</summary>

- or alternatively as

</details>

<details><summary>Full source</summary>

or alternatively as

</details>

<!-- uri: book://sicp/ch1/sec1.1.6/p125 -->

## 1.1.6 · (define (>= x y) (not (<

> [!summary] Takeaway
> (define (>= x y) (not (< x y)))

**Key:** (define (>= x y) (not (< x y))) The source illustrates (define (>= x y) (not (<.

<details><summary>Brief (verbatim)</summary>

- (define (>= x y) (not (< x y)))

</details>

<details><summary>Full source</summary>

(define (>= x y) 
  (not (< x y)))

</details>

```scheme
(define (>= x y) 
  (not (< x y)))
```

<!-- uri: book://sicp/ch1/sec1.1.6/p126 -->

## 1.1.6 · Exercise 1.1: Below is a sequence

> [!summary] Takeaway
> Exercise 1.1: Below is a sequence of expressions.

**Key:** Exercise 1.1: Below is a sequence of expressions. What is the result printed by the interpreter in response to each expression?

<details><summary>Brief (verbatim)</summary>

- Exercise 1.1: Below is a sequence of expressions.
- What is the result printed by the interpreter in response to each expression?

</details>

<details><summary>Full source</summary>

Exercise 1.1: Below is a sequence of expressions.
What is the result printed by the interpreter in response to each expression?
Assume that the sequence is to be evaluated in the order in which it is
presented. 10 ( + 5 3 4 ) ( - 9 1 ) ( / 6 2 ) ( + ( * 2 4 ) ( - 4 6 )) ( define a 3 ) ( define b ( + a 1 )) ( + a b ( * a b )) ( = a b ) ( if ( and ( > b a ) ( < b ( * a b ))) b
    a ) ( cond (( = a 4 ) 6 ) (( = b 4 ) ( + 6 7 a )) ( [[else]] 25 )) ( + 2 ( if ( > b a ) b a )) ( * ( cond (( > a b ) a ) (( < a b ) b ) ( [[else]] -1 )) ( + a 1 ))

</details>

<!-- uri: book://sicp/ch1/sec1.1.6/p127 -->

## 1.1.6 · Exercise 1.2: Translate the following expression

> [!summary] Takeaway
> Exercise 1.2: Translate the following expression into prefix form: 5 + 4 + ( 2 − ( 3 − ( 6 + 4 5 ) ) ) 3 ( 6 − 2 ) ( 2 − 7 ) .

**Key:** Exercise 1.2: Translate the following expression into prefix form: 5 + 4 + ( 2 − ( 3 − ( 6 + 4 5 ) ) ) 3 ( 6 − 2 ) ( 2 − 7 ) . The source illustrates exercise 1.2: translate the following expression.

<details><summary>Brief (verbatim)</summary>

- Exercise 1.2: Translate the following expression into prefix form: 5 + 4 + ( 2 − ( 3 − ( 6 + 4 5 ) ) ) 3 ( 6 − 2 ) ( 2 − 7 ) .

</details>

<details><summary>Full source</summary>

Exercise 1.2: Translate the following expression
into [[prefix]] form: 5 + 4 + ( 2 − ( 3 − ( 6 + 4 5 ) ) ) 3 ( 6 − 2 ) ( 2 − 7 ) .

</details>

<!-- uri: book://sicp/ch1/sec1.1.6/p128 -->

## 1.1.6 · Exercise 1.3: Define a procedure that

> [!summary] Takeaway
> Exercise 1.3: Define a procedure that takes three numbers as arguments and returns the sum of the squares of the two larger numbers.

**Key:** Exercise 1.3: Define a procedure that takes three numbers as arguments and returns the sum of the squares of the two larger numbers. The source illustrates exercise 1.3: define a procedure that.

<details><summary>Brief (verbatim)</summary>

- Exercise 1.3: Define a procedure that takes three numbers as arguments and returns the sum of the squares of the two larger numbers.

</details>

<details><summary>Full source</summary>

Exercise 1.3: Define a procedure that takes three
numbers as arguments and returns the sum of the squares of the two larger
numbers.

</details>

<!-- uri: book://sicp/ch1/sec1.1.6/p129 -->

## 1.1.6 · Exercise 1.4: Observe that our model

> [!summary] Takeaway
> Exercise 1.4: Observe that our model of evaluation allows for combinations whose operators are compound expressions.

**Key:** Exercise 1.4: Observe that our model of evaluation allows for combinations whose operators are compound expressions. Use this observation to describe the behavior of the following procedure: ( define ( a-plus-abs-b a b ) (( if ( > b 0 ) + - ) a b ))

<details><summary>Brief (verbatim)</summary>

- Exercise 1.4: Observe that our model of evaluation allows for combinations whose operators are compound expressions.
- Use this observation to describe the behavior of the following procedure: ( define ( a-plus-abs-b a b ) (( if ( > b 0 ) + - ) a b ))

</details>

<details><summary>Full source</summary>

Exercise 1.4: Observe that our model of
evaluation allows for combinations whose operators [[are]] [[compound]] expressions.
[[Use]] this observation to describe the behavior of the following procedure: ( define ( [[a-plus-[[abs]]-b]] a b ) (( if ( > b 0 ) + - ) a b ))

</details>

<!-- uri: book://sicp/ch1/sec1.1.6/p130 -->

## 1.1.6 · Exercise 1.5: Ben Bitdiddle has invented

> [!summary] Takeaway
> Exercise 1.5: Ben Bitdiddle has invented a test to determine whether the interpreter he is faced with is using applicative-order evaluation or normal-order evaluation.

**Key:** Exercise 1.5: Ben Bitdiddle has invented a test to determine whether the interpreter he is faced with is using applicative-order evaluation or normal-order evaluation. He defines the following two procedures: ( define ( p ) ( p )) ( define ( test x y ) ( if ( = x 0 ) 0 y )) Then he evaluates the expression ( test 0 ( p )) What behavior will Ben observe with an interpreter that uses applicative-order evaluation?

<details><summary>Brief (verbatim)</summary>

- Exercise 1.5: Ben Bitdiddle has invented a test to determine whether the interpreter he is faced with is using applicative-order evaluation or normal-order evaluation.
- He defines the following two procedures: ( define ( p ) ( p )) ( define ( test x y ) ( if ( = x 0 ) 0 y )) Then he evaluates the expression ( test 0 ( p )) What behavior will Ben observe with an interpreter that uses applicative-order evaluation?

</details>

<details><summary>Full source</summary>

Exercise 1.5: [[Ben]] Bitdiddle has invented a test
to determine whether the interpreter he is faced with is using
[[applicative-order]] evaluation or [[normal-order]] evaluation.  He defines the
following two [[procedures]]: ( define ( p ) ( p )) ( define ( test x y ) ( if ( = x 0 ) 0 y )) Then he evaluates the expression ( test 0 ( p )) What behavior will [[Ben]] observe with an interpreter that uses [[applicative-order]]
evaluation?  What behavior will he observe with an interpreter that uses
[[normal-order]] evaluation?  Explain your answer.  (Assume that the evaluation
rule for the special form if is the same whether the interpreter is
using normal or applicative order: The predicate expression is evaluated first,
and the result determines whether to [[evaluate]] the consequent or the alternative
expression.)

</details>

<!-- uri: book://sicp/ch1/sec1.1.7/p131 -->

## 1.1.7 · Procedures, as introduced above, are much

> [!summary] Takeaway
> Procedures, as introduced above, are much like ordinary mathematical functions.

**Key:** Procedures, as introduced above, are much like ordinary mathematical functions. They specify a value that is determined by one or more parameters.

<details><summary>Brief (verbatim)</summary>

- Procedures, as introduced above, are much like ordinary mathematical functions.
- They specify a value that is determined by one or more parameters.

</details>

<details><summary>Full source</summary>

[[Procedures]], as introduced above, [[are]] much like ordinary mathematical functions.
They specify a value that is determined by [[one]] or more parameters.  [[But]] there
is an important difference between mathematical functions and computer
[[procedures]].  [[Procedures]] must be effective.

</details>

<!-- uri: book://sicp/ch1/sec1.1.7/p132 -->

## 1.1.7 · As a case in point, consider

> [!summary] Takeaway
> As a case in point, consider the problem of computing square roots.

**Key:** As a case in point, consider the problem of computing square roots. We can define the square-root function as

<details><summary>Brief (verbatim)</summary>

- As a case in point, consider the problem of computing square roots.
- We can define the square-root function as

</details>

<details><summary>Full source</summary>

As a case in point, consider the problem of computing square roots.  We can
define the square-root function as

</details>

<!-- uri: book://sicp/ch1/sec1.1.7/p133 -->

## 1.1.7 · (define (sqrt x) (the y (and

> [!summary] Takeaway
> (define (sqrt x) (the y (and (>= y 0) (= (square y) x))))

**Key:** (define (sqrt x) (the y (and (>= y 0) (= (square y) x)))) The source illustrates (define (sqrt x) (the y (and.

<details><summary>Brief (verbatim)</summary>

- (define (sqrt x) (the y (and (>= y 0) (= (square y) x))))

</details>

<details><summary>Full source</summary>

(define ([[sqrt]] x)
  (the y (and (>= y 0) 
              (= (square y) x))))

</details>

```scheme
(define (sqrt x)
  (the y (and (>= y 0) 
              (= (square y) x))))
```

<!-- uri: book://sicp/ch1/sec1.1.7/p134 -->

## 1.1.7 · This only begs the question

> [!summary] Takeaway
> This only begs the question.

**Key:** This only begs the question. The source illustrates this only begs the question.

<details><summary>Brief (verbatim)</summary>

- This only begs the question.

</details>

<details><summary>Full source</summary>

This only begs the question.

</details>

<!-- uri: book://sicp/ch1/sec1.1.7/p135 -->

## 1.1.7 · The contrast between function and procedure

> [!summary] Takeaway
> The contrast between function and procedure is a reflection of the general distinction between describing properties of things and describing how to do things, or, as it is sometimes referred to, the distinction between declarative knowledge and imperative knowledge.

**Key:** The contrast between function and procedure is a reflection of the general distinction between describing properties of things and describing how to do things, or, as it is sometimes referred to, the distinction between declarative knowledge and imperative knowledge. In mathematics we are usually concerned with declarative (what is) descriptions, whereas in computer science we are usually concerned with imperative (how to) descriptions.

<details><summary>Brief (verbatim)</summary>

- The contrast between function and procedure is a reflection of the general distinction between describing properties of things and describing how to do things, or, as it is sometimes referred to, the distinction between declarative knowledge and imperative knowledge.
- In mathematics we are usually concerned with declarative (what is) descriptions, whereas in computer science we are usually concerned with imperative (how to) descriptions.

</details>

<details><summary>Full source</summary>

The contrast between function and procedure is a reflection of the general
distinction between describing properties of things and describing [[how]] to do
things, or, as it is sometimes referred to, the distinction between [[declarative]]
knowledge and imperative knowledge.  In mathematics we [[are]] usually concerned
with [[declarative]] (what is) descriptions, whereas in computer science we [[are]]
usually concerned with imperative ([[how]] to) descriptions. 20

</details>

<!-- uri: book://sicp/ch1/sec1.1.7/p136 -->

## 1.1.7 · How does one compute square roots?

> [!summary] Takeaway
> How does one compute square roots?

**Key:** How does one compute square roots? The most common way is to use Newton’s method of successive approximations, which says that whenever we have a guess y for the value of the square root of a number x , we can perform a simple manipulation to get a better guess (one closer to the actual square root) by averaging y with x / y .

<details><summary>Brief (verbatim)</summary>

- How does one compute square roots?
- The most common way is to use Newton’s method of successive approximations, which says that whenever we have a guess y for the value of the square root of a number x , we can perform a simple manipulation to get a better guess (one closer to the actual square root) by averaging y with x / y .

</details>

<details><summary>Full source</summary>

[[How]] [[does]] [[one]] compute square roots?  The most common way is to [[use]] [[Newton]]’s
method of successive approximations, which says that whenever we have a guess y for the value of the square root of a number x , we can perform a
simple manipulation to get a better guess ([[one]] closer to the actual square
root) by averaging y with x / y . 21 For example, we can compute the square root of 2 as follows.
Suppose our initial guess is 1:

</details>

<!-- uri: book://sicp/ch1/sec1.1.7/p137 -->

## 1.1.7 · Guess Quotient Average 1 (2/1) =

> [!summary] Takeaway
> Guess Quotient Average 1 (2/1) = 2 ((2 + 1)/2) = 1.5 1.5 (2/1.5) ((1.3333 + 1.5)/2) = 1.3333 = 1.4167 1.4167 (2/1.4167) ((1.4167 + 1.4118)/2) = 1.4118 = 1.4142 1.4142 ... ...

**Key:** Guess Quotient Average 1 (2/1) = 2 ((2 + 1)/2) = 1.5 1.5 (2/1.5) ((1.3333 + 1.5)/2) = 1.3333 = 1.4167 1.4167 (2/1.4167) ((1.4167 + 1.4118)/2) = 1.4118 = 1.4142 1.4142 ... ... The source illustrates guess quotient average 1 (2/1) =.

<details><summary>Brief (verbatim)</summary>

- Guess Quotient Average 1 (2/1) = 2 ((2 + 1)/2) = 1.5 1.5 (2/1.5) ((1.3333 + 1.5)/2) = 1.3333 = 1.4167 1.4167 (2/1.4167) ((1.4167 + 1.4118)/2) = 1.4118 = 1.4142 1.4142 ... ...

</details>

<details><summary>Full source</summary>

Guess     Quotient      Average

1         (2/1)  = 2    ((2 + 1)/2)  = 1.5

1.5       (2/1.5)       ((1.3333 + 1.5)/2)
            = 1.3333      = 1.4167

1.4167    (2/1.4167)    ((1.4167 + 1.4118)/2) 
            = 1.4118      = 1.4142  

1.4142    ...           ...

</details>

```scheme
Guess     Quotient      Average

1         (2/1)  = 2    ((2 + 1)/2)  = 1.5

1.5       (2/1.5)       ((1.3333 + 1.5)/2)
            = 1.3333      = 1.4167

1.4167    (2/1.4167)    ((1.4167 + 1.4118)/2) 
            = 1.4118      = 1.4142  

1.4142    ...           ...
```

<!-- uri: book://sicp/ch1/sec1.1.7/p138 -->

## 1.1.7 · Continuing this process, we obtain better

> [!summary] Takeaway
> Continuing this process, we obtain better and better approximations to the square root.

**Key:** Continuing this process, we obtain better and better approximations to the square root. The source illustrates continuing this process, we obtain better.

<details><summary>Brief (verbatim)</summary>

- Continuing this process, we obtain better and better approximations to the square root.

</details>

<details><summary>Full source</summary>

Continuing this process, we obtain better and better approximations to the
square root.

</details>

<!-- uri: book://sicp/ch1/sec1.1.7/p139 -->

## 1.1.7 · Now let’s formalize the process in

> [!summary] Takeaway
> Now let’s formalize the process in terms of procedures.

**Key:** Now let’s formalize the process in terms of procedures. We start with a value for the radicand (the number whose square root we are trying to compute) and a value for the guess.

<details><summary>Brief (verbatim)</summary>

- Now let’s formalize the process in terms of procedures.
- We start with a value for the radicand (the number whose square root we are trying to compute) and a value for the guess.

</details>

<details><summary>Full source</summary>

Now let’s formalize the process in terms of [[procedures]].  We start with a value
for the radicand (the number whose square root we [[are]] trying to compute) and a
value for the guess.  If the guess is good enough for our purposes, we [[are]]
done; if not, we must repeat the process with an improved guess.  We write this
basic strategy as a procedure:

</details>

<!-- uri: book://sicp/ch1/sec1.1.7/p140 -->

## 1.1.7 · (define (sqrt-iter guess x) (if (good-enough?

> [!summary] Takeaway
> (define (sqrt-iter guess x) (if (good-enough? guess x) guess (sqrt-iter (improve guess x) x)))

**Key:** (define (sqrt-iter guess x) (if (good-enough? guess x) guess (sqrt-iter (improve guess x) x))) The source illustrates (define (sqrt-iter guess x) (if (good-enough?.

<details><summary>Brief (verbatim)</summary>

- (define (sqrt-iter guess x) (if (good-enough? guess x) guess (sqrt-iter (improve guess x) x)))

</details>

<details><summary>Full source</summary>

(define ([[[[[[sqrt]]-iter]]]] guess x)
  (if ([[[[good-enough]]]]? guess x)
      guess
      ([[[[[[sqrt]]-iter]]]] (improve guess x) x)))

</details>

```scheme
(define (sqrt-iter guess x)
  (if (good-enough? guess x)
      guess
      (sqrt-iter (improve guess x) x)))
```

<!-- uri: book://sicp/ch1/sec1.1.7/p141 -->

## 1.1.7 · A guess is improved by averaging

> [!summary] Takeaway
> A guess is improved by averaging it with the quotient of the radicand and the old guess:

**Key:** A guess is improved by averaging it with the quotient of the radicand and the old guess: The source illustrates a guess is improved by averaging.

<details><summary>Brief (verbatim)</summary>

- A guess is improved by averaging it with the quotient of the radicand and the old guess:

</details>

<details><summary>Full source</summary>

A guess is improved by averaging it with the quotient of the radicand and the
old guess:

</details>

<!-- uri: book://sicp/ch1/sec1.1.7/p142 -->

## 1.1.7 · (define (improve guess x) (average guess

> [!summary] Takeaway
> (define (improve guess x) (average guess (/ x guess)))

**Key:** (define (improve guess x) (average guess (/ x guess))) The source illustrates (define (improve guess x) (average guess.

<details><summary>Brief (verbatim)</summary>

- (define (improve guess x) (average guess (/ x guess)))

</details>

<details><summary>Full source</summary>

(define (improve guess x)
  (average guess (/ x guess)))

</details>

```scheme
(define (improve guess x)
  (average guess (/ x guess)))
```

<!-- uri: book://sicp/ch1/sec1.1.7/p143 -->

## 1.1.7 · where

> [!summary] Takeaway
> where

**Key:** where The source illustrates where.

<details><summary>Brief (verbatim)</summary>

- where

</details>

<details><summary>Full source</summary>

where

</details>

<!-- uri: book://sicp/ch1/sec1.1.7/p144 -->

## 1.1.7 · (define (average x y) (/ (+

> [!summary] Takeaway
> (define (average x y) (/ (+ x y) 2))

**Key:** (define (average x y) (/ (+ x y) 2)) The source illustrates (define (average x y) (/ (+.

<details><summary>Brief (verbatim)</summary>

- (define (average x y) (/ (+ x y) 2))

</details>

<details><summary>Full source</summary>

(define (average x y) 
  (/ (+ x y) 2))

</details>

```scheme
(define (average x y) 
  (/ (+ x y) 2))
```

<!-- uri: book://sicp/ch1/sec1.1.7/p145 -->

## 1.1.7 · We also have to say what

> [!summary] Takeaway
> We also have to say what we mean by “good enough.” The following will do for illustration, but it is not really a very good test.

**Key:** We also have to say what we mean by “good enough.” The following will do for illustration, but it is not really a very good test. (See Exercise 1.7 .) The idea is to improve the answer until it is close enough so that its square differs from the radicand by less than a predetermined tolerance (here 0.001): 22

<details><summary>Brief (verbatim)</summary>

- We also have to say what we mean by “good enough.” The following will do for illustration, but it is not really a very good test.
- (See Exercise 1.7 .) The idea is to improve the answer until it is close enough so that its square differs from the radicand by less than a predetermined tolerance (here 0.001): 22

</details>

<details><summary>Full source</summary>

We also have to say what we mean by “good enough.”  The following will do for
illustration, [[but]] it is not really a very good test.  (See Exercise 1.7 .)  
The idea is to improve the answer until it is close
enough so that its square differs from the radicand by less than a
predetermined tolerance ([[here]] 0.001): 22

</details>

<!-- uri: book://sicp/ch1/sec1.1.7/p146 -->

## 1.1.7 · (define (good-enough? guess x) (< (abs

> [!summary] Takeaway
> (define (good-enough? guess x) (< (abs (- (square guess) x)) 0.001))

**Key:** (define (good-enough? guess x) (< (abs (- (square guess) x)) 0.001)) The source illustrates (define (good-enough? guess x) (< (abs.

<details><summary>Brief (verbatim)</summary>

- (define (good-enough? guess x) (< (abs (- (square guess) x)) 0.001))

</details>

<details><summary>Full source</summary>

(define ([[[[good-enough]]]]? guess x)
  (< ([[abs]] (- (square guess) x)) 0.001))

</details>

```scheme
(define (good-enough? guess x)
  (< (abs (- (square guess) x)) 0.001))
```

<!-- uri: book://sicp/ch1/sec1.1.7/p147 -->

## 1.1.7 · Finally, we need a way to

> [!summary] Takeaway
> Finally, we need a way to get started.

**Key:** Finally, we need a way to get started. For instance, we can always guess that the square root of any number is 1: 23

<details><summary>Brief (verbatim)</summary>

- Finally, we need a way to get started.
- For instance, we can always guess that the square root of any number is 1: 23

</details>

<details><summary>Full source</summary>

Finally, we need a way to get started.  For instance, we can always guess that
the square root of [[any]] number is 1: 23

</details>

<!-- uri: book://sicp/ch1/sec1.1.7/p148 -->

## 1.1.7 · (define (sqrt x) (sqrt-iter 1.0 x))

> [!summary] Takeaway
> (define (sqrt x) (sqrt-iter 1.0 x))

**Key:** (define (sqrt x) (sqrt-iter 1.0 x)) The source illustrates (define (sqrt x) (sqrt-iter 1.0 x)).

<details><summary>Brief (verbatim)</summary>

- (define (sqrt x) (sqrt-iter 1.0 x))

</details>

<details><summary>Full source</summary>

(define ([[sqrt]] x)
  ([[[[[[sqrt]]-iter]]]] 1.0 x))

</details>

```scheme
(define (sqrt x)
  (sqrt-iter 1.0 x))
```

<!-- uri: book://sicp/ch1/sec1.1.7/p149 -->

## 1.1.7 · If we type these definitions to

> [!summary] Takeaway
> If we type these definitions to the interpreter, we can use sqrt just as we can use any procedure:

**Key:** If we type these definitions to the interpreter, we can use sqrt just as we can use any procedure: The source illustrates if we type these definitions to.

<details><summary>Brief (verbatim)</summary>

- If we type these definitions to the interpreter, we can use sqrt just as we can use any procedure:

</details>

<details><summary>Full source</summary>

If we type these definitions to the interpreter, we can [[use]] [[sqrt]] just as
we can [[use]] [[any]] procedure:

</details>

<!-- uri: book://sicp/ch1/sec1.1.7/p150 -->

## 1.1.7 · (sqrt 9) 3.00009155413138 (sqrt (+ 100

> [!summary] Takeaway
> (sqrt 9) 3.00009155413138 (sqrt (+ 100 37)) 11.704699917758145 (sqrt (+ (sqrt 2) (sqrt 3))) 1.7739279023207892 (square (sqrt 1000)) 1000.000369924366

**Key:** (sqrt 9) 3.00009155413138 (sqrt (+ 100 37)) 11.704699917758145 (sqrt (+ (sqrt 2) (sqrt 3))) 1.7739279023207892 (square (sqrt 1000)) 1000.000369924366 The source illustrates (sqrt 9) 3.00009155413138 (sqrt (+ 100.

<details><summary>Brief (verbatim)</summary>

- (sqrt 9) 3.00009155413138 (sqrt (+ 100 37)) 11.704699917758145 (sqrt (+ (sqrt 2) (sqrt 3))) 1.7739279023207892 (square (sqrt 1000)) 1000.000369924366

</details>

<details><summary>Full source</summary>

([[sqrt]] 9)
3.00009155413138

([[sqrt]] (+ 100 37))
11.704699917758145

([[sqrt]] (+ ([[sqrt]] 2) ([[sqrt]] 3)))
1.7739279023207892

(square ([[sqrt]] 1000))
1000.000369924366

</details>

```scheme
(sqrt 9)
3.00009155413138

(sqrt (+ 100 37))
11.704699917758145

(sqrt (+ (sqrt 2) (sqrt 3)))
1.7739279023207892

(square (sqrt 1000))
1000.000369924366
```

<!-- uri: book://sicp/ch1/sec1.1.7/p151 -->

## 1.1.7 · The sqrt program also illustrates that

> [!summary] Takeaway
> The sqrt program also illustrates that the simple procedural language we have introduced so far is sufficient for writing any purely numerical program that one could write in, say, C or Pascal.

**Key:** The sqrt program also illustrates that the simple procedural language we have introduced so far is sufficient for writing any purely numerical program that one could write in, say, C or Pascal. This might seem surprising, since we have not included in our language any iterative (looping) constructs that direct the computer to do something over and over again.

<details><summary>Brief (verbatim)</summary>

- The sqrt program also illustrates that the simple procedural language we have introduced so far is sufficient for writing any purely numerical program that one could write in, say, C or Pascal.
- This might seem surprising, since we have not included in our language any iterative (looping) constructs that direct the computer to do something over and over again.

</details>

<details><summary>Full source</summary>

The [[sqrt]] program also illustrates that the simple [[procedural]] language we
have introduced so far is sufficient for writing [[any]] purely numerical program
that [[one]] could write in, say, C or [[Pascal]].  This might seem surprising, since
we have not included in our language [[any]] iterative (looping) constructs that
direct the computer to do something over and over again. [[[[[[Sqrt]]-iter]]]] , on
the other hand, demonstrates [[how]] iteration can be accomplished using no special
construct other than the ordinary ability to call a procedure. 24

</details>

<!-- uri: book://sicp/ch1/sec1.1.7/p152 -->

## 1.1.7 · Exercise 1.6: Alyssa P

> [!summary] Takeaway
> Exercise 1.6: Alyssa P.

**Key:** Exercise 1.6: Alyssa P. Hacker doesn’t see why if needs to be provided as a special form.

<details><summary>Brief (verbatim)</summary>

- Exercise 1.6: Alyssa P.
- Hacker doesn’t see why if needs to be provided as a special form.

</details>

<details><summary>Full source</summary>

Exercise 1.6: [[Alyssa]] P. Hacker doesn’t see why if needs to be provided as a special form.  “Why can’t I just define it
as an ordinary procedure in terms of cond ?” she asks.  [[Alyssa]]’s friend
Eva Lu Ator claims this can [[indeed]] be done, and she defines a new version of if : ( define ( new-if predicate 
                then-clause 
                [[else]]-clause ) ( cond ( predicate then-clause ) ( [[else]] [[else]]-clause ))) Eva demonstrates the program for [[Alyssa]]: ( new-if ( = 2 3 ) 0 5 ) 5 ( new-if ( = 1 1 ) 0 5 ) 0 [[Delighted]], [[Alyssa]] uses new-if to rewrite the square-root program: ( define ( [[[[[[sqrt]]-iter]]]] guess x ) ( new-if ( [[[[good-enough]]]]? guess x ) guess ( [[[[[[sqrt]]-iter]]]] ( improve guess x ) x ))) What happens when [[Alyssa]] attempts to [[use]] this to compute square roots?
Explain.

</details>

<!-- uri: book://sicp/ch1/sec1.1.7/p153 -->

## 1.1.7 · Exercise 1.7: The good-enough? test used

> [!summary] Takeaway
> Exercise 1.7: The good-enough? test used in computing square roots will not be very effective for finding the square roots of very small numbers.

**Key:** Exercise 1.7: The good-enough? test used in computing square roots will not be very effective for finding the square roots of very small numbers. Also, in real computers, arithmetic operations are almost always performed with limited precision.

<details><summary>Brief (verbatim)</summary>

- Exercise 1.7: The good-enough? test used in computing square roots will not be very effective for finding the square roots of very small numbers.
- Also, in real computers, arithmetic operations are almost always performed with limited precision.

</details>

<details><summary>Full source</summary>

Exercise 1.7: The [[[[good-enough]]]]? test used
in computing square roots will not be very effective for finding the square
roots of very small numbers.  Also, in real computers, arithmetic operations
[[are]] almost always performed with limited precision.  This makes our test
inadequate for very large numbers.  Explain these statements, with examples
showing [[how]] the test fails for small and large numbers.  An alternative
strategy for implementing [[[[good-enough]]]]? is to watch [[how]] guess changes from [[one]] iteration to the [[next]] and to stop when the change is a very
small fraction of the guess.  [[Design]] a square-root procedure that uses this
kind of end test.  [[Does]] this work better for small and large numbers?

</details>

<!-- uri: book://sicp/ch1/sec1.1.7/p154 -->

## 1.1.7 · Exercise 1.8: Newton’s method for cube

> [!summary] Takeaway
> Exercise 1.8: Newton’s method for cube roots is based on the fact that if y is an approximation to the cube root of x , then a better approximation is given by the value x / y 2 + 2 y 3 .

**Key:** Exercise 1.8: Newton’s method for cube roots is based on the fact that if y is an approximation to the cube root of x , then a better approximation is given by the value x / y 2 + 2 y 3 . Use this formula to implement a cube-root procedure analogous to the square-root procedure.

<details><summary>Brief (verbatim)</summary>

- Exercise 1.8: Newton’s method for cube roots is based on the fact that if y is an approximation to the cube root of x , then a better approximation is given by the value x / y 2 + 2 y 3 .
- Use this formula to implement a cube-root procedure analogous to the square-root procedure.

</details>

<details><summary>Full source</summary>

Exercise 1.8: [[Newton]]’s method for cube roots is
based on the fact that if y is an approximation to the cube root of x ,
then a better approximation is given by the value x / y 2 + 2 y 3 . [[Use]] this formula to implement a [[cube-root]] procedure analogous to the
square-root procedure.  (In 1.3.4 we will see [[how]] to implement
[[Newton]]’s method in general as an abstraction of these square-root and [[cube-root]]
[[procedures]].)

</details>

<!-- uri: book://sicp/ch1/sec1.1.8/p155 -->

## 1.1.8 · Sqrt is our first example of

> [!summary] Takeaway
> Sqrt is our first example of a process defined by a set of mutually defined procedures.

**Key:** Sqrt is our first example of a process defined by a set of mutually defined procedures. Notice that the definition of sqrt-iter is recursive ; that is, the procedure is defined in terms of itself.

<details><summary>Brief (verbatim)</summary>

- Sqrt is our first example of a process defined by a set of mutually defined procedures.
- Notice that the definition of sqrt-iter is recursive ; that is, the procedure is defined in terms of itself.

</details>

<details><summary>Full source</summary>

[[Sqrt]] is our first example of a process defined by a set of mutually
defined [[procedures]].  Notice that the definition of [[[[[[sqrt]]-iter]]]] is recursive ; that is, the procedure is defined in terms of itself.  The
idea of being able to define a procedure in terms of itself may be disturbing;
it may seem unclear [[how]] such a “circular” definition could make sense at all,
much less specify a well-defined process to be carried out by a computer.  This
will be addressed more carefully in 1.2 .  [[But]] first let’s
consider some other important points illustrated by the [[sqrt]] example.

</details>

<!-- uri: book://sicp/ch1/sec1.1.8/p156 -->

## 1.1.8 · Observe that the problem of computing

> [!summary] Takeaway
> Observe that the problem of computing square roots breaks up naturally into a number of subproblems: how to tell whether a guess is good enough, how to improve a guess, and so on.

**Key:** Observe that the problem of computing square roots breaks up naturally into a number of subproblems: how to tell whether a guess is good enough, how to improve a guess, and so on. Each of these tasks is accomplished by a separate procedure.

<details><summary>Brief (verbatim)</summary>

- Observe that the problem of computing square roots breaks up naturally into a number of subproblems: how to tell whether a guess is good enough, how to improve a guess, and so on.
- Each of these tasks is accomplished by a separate procedure.

</details>

<details><summary>Full source</summary>

Observe that the problem of computing square roots breaks up naturally into a
number of subproblems: [[how]] to tell whether a guess is good enough, [[how]] to
improve a guess, and so on.  Each of these tasks is accomplished by a separate
procedure.  The entire [[sqrt]] program can be viewed as a cluster of
[[procedures]] (shown in [[Figure]] 1.2 ) that mirrors the decomposition of the
problem into subproblems.

</details>

<!-- uri: book://sicp/ch1/sec1.1.8/p157 -->

## 1.1.8 · Figure 1.2: Procedural decomposition of the

> [!summary] Takeaway
> Figure 1.2: Procedural decomposition of the sqrt program.

**Key:** Figure 1.2: Procedural decomposition of the sqrt program. The source illustrates figure 1.2: procedural decomposition of the.

<details><summary>Brief (verbatim)</summary>

- Figure 1.2: Procedural decomposition of the sqrt program.

</details>

<details><summary>Full source</summary>

[[Figure]] 1.2: [[Procedural]] decomposition of the [[sqrt]] program.

</details>

<!-- uri: book://sicp/ch1/sec1.1.8/p158 -->

## 1.1.8 · The importance of this decomposition strategy

> [!summary] Takeaway
> The importance of this decomposition strategy is not simply that one is dividing the program into parts.

**Key:** The importance of this decomposition strategy is not simply that one is dividing the program into parts. After all, we could take any large program and divide it into parts—the first ten lines, the next ten lines, the next ten lines, and so on.

<details><summary>Brief (verbatim)</summary>

- The importance of this decomposition strategy is not simply that one is dividing the program into parts.
- After all, we could take any large program and divide it into parts—the first ten lines, the next ten lines, the next ten lines, and so on.

</details>

<details><summary>Full source</summary>

The importance of this decomposition strategy is not simply that [[one]] is
dividing the program into parts.  After all, we could take [[any]] large program
and divide it into parts—the first ten lines, the [[next]] ten lines, the [[next]]
ten lines, and so on.  Rather, it is crucial that each procedure accomplishes
an identifiable task that can be used as a module in defining other [[procedures]].
For example, when we define the [[[[good-enough]]]]? procedure in terms of square , we [[are]] able to regard the square procedure as a “black
box.”  We [[are]] not at that moment concerned with [[how]] the procedure
computes its result, only with the fact that it computes the square.  The
details of [[how]] the square is computed can be suppressed, to be considered at a
later time.  [[Indeed]], as far as the [[[[good-enough]]]]? procedure is concerned, square is not quite a procedure [[but]] rather an abstraction of a
procedure, a so-called [[procedural]] abstraction .  At this level of
abstraction, [[any]] procedure that computes the square is equally good.

</details>

<!-- uri: book://sicp/ch1/sec1.1.8/p159 -->

## 1.1.8 · Thus, considering only the values they

> [!summary] Takeaway
> Thus, considering only the values they return, the following two procedures for squaring a number should be indistinguishable.

**Key:** Thus, considering only the values they return, the following two procedures for squaring a number should be indistinguishable. Each takes a numerical argument and produces the square of that number as the value.

<details><summary>Brief (verbatim)</summary>

- Thus, considering only the values they return, the following two procedures for squaring a number should be indistinguishable.
- Each takes a numerical argument and produces the square of that number as the value.

</details>

<details><summary>Full source</summary>

Thus, considering only the values they return, the following two [[procedures]] for
squaring a number should be indistinguishable.  Each takes a numerical argument
and produces the square of that number as the value. 25

</details>

<!-- uri: book://sicp/ch1/sec1.1.8/p160 -->

## 1.1.8 · (define (square x) (* x x))

> [!summary] Takeaway
> (define (square x) (* x x)) (define (square x) (exp (double (log x)))) (define (double x) (+ x x))

**Key:** (define (square x) (* x x)) (define (square x) (exp (double (log x)))) (define (double x) (+ x x)) The source illustrates (define (square x) (* x x)).

<details><summary>Brief (verbatim)</summary>

- (define (square x) (* x x)) (define (square x) (exp (double (log x)))) (define (double x) (+ x x))

</details>

<details><summary>Full source</summary>

(define (square x) (* x x))

(define (square x) 
  (exp (double (log x))))

(define (double x) (+ x x))

</details>

```scheme
(define (square x) (* x x))

(define (square x) 
  (exp (double (log x))))

(define (double x) (+ x x))
```

<!-- uri: book://sicp/ch1/sec1.1.8/p161 -->

## 1.1.8 · So a procedure definition should be

> [!summary] Takeaway
> So a procedure definition should be able to suppress detail.

**Key:** So a procedure definition should be able to suppress detail. The users of the procedure may not have written the procedure themselves, but may have obtained it from another programmer as a black box.

<details><summary>Brief (verbatim)</summary>

- So a procedure definition should be able to suppress detail.
- The users of the procedure may not have written the procedure themselves, but may have obtained it from another programmer as a black box.

</details>

<details><summary>Full source</summary>

So a procedure definition should be able to suppress detail.  The users of the
procedure may not have written the procedure themselves, [[but]] may have obtained
it from [[another]] programmer as a black box.  A user should not need to know [[how]]
the procedure is implemented in order to [[use]] it.

</details>

<!-- uri: book://sicp/ch1/sec1.1.8/p162 -->

## 1.1.8 · One detail of a procedure’s implementation

> [!summary] Takeaway
> One detail of a procedure’s implementation that should not matter to the user of the procedure is the implementer’s choice of names for the procedure’s formal parameters.

**Key:** One detail of a procedure’s implementation that should not matter to the user of the procedure is the implementer’s choice of names for the procedure’s formal parameters. Thus, the following procedures should not be distinguishable:

<details><summary>Brief (verbatim)</summary>

- One detail of a procedure’s implementation that should not matter to the user of the procedure is the implementer’s choice of names for the procedure’s formal parameters.
- Thus, the following procedures should not be distinguishable:

</details>

<details><summary>Full source</summary>

[[One]] detail of a procedure’s implementation that should not matter to the user
of the procedure is the implementer’s choice of names for the procedure’s
formal parameters.  Thus, the following [[procedures]] should not be
distinguishable:

</details>

<!-- uri: book://sicp/ch1/sec1.1.8/p163 -->

## 1.1.8 · (define (square x) (* x x))

> [!summary] Takeaway
> (define (square x) (* x x)) (define (square y) (* y y))

**Key:** (define (square x) (* x x)) (define (square y) (* y y)) The source illustrates (define (square x) (* x x)).

<details><summary>Brief (verbatim)</summary>

- (define (square x) (* x x)) (define (square y) (* y y))

</details>

<details><summary>Full source</summary>

(define (square x) (* x x))
(define (square y) (* y y))

</details>

```scheme
(define (square x) (* x x))
(define (square y) (* y y))
```

<!-- uri: book://sicp/ch1/sec1.1.8/p164 -->

## 1.1.8 · This principle—that the meaning of a

> [!summary] Takeaway
> This principle—that the meaning of a procedure should be independent of the parameter names used by its author—seems on the surface to be self-evident, but its consequences are profound.

**Key:** This principle—that the meaning of a procedure should be independent of the parameter names used by its author—seems on the surface to be self-evident, but its consequences are profound. The simplest consequence is that the parameter names of a procedure must be local to the body of the procedure.

<details><summary>Brief (verbatim)</summary>

- This principle—that the meaning of a procedure should be independent of the parameter names used by its author—seems on the surface to be self-evident, but its consequences are profound.
- The simplest consequence is that the parameter names of a procedure must be local to the body of the procedure.

</details>

<details><summary>Full source</summary>

This principle—that the meaning of a procedure should be independent of the
parameter names used by its author—seems on the surface to be [[self-evident]],
[[but]] its consequences [[are]] profound.  The simplest consequence is that the
parameter names of a procedure must be local to the body of the procedure.  For
example, we used square in the definition of [[[[good-enough]]]]? in our
square-root procedure:

</details>

<!-- uri: book://sicp/ch1/sec1.1.8/p165 -->

## 1.1.8 · (define (good-enough? guess x) (< (abs

> [!summary] Takeaway
> (define (good-enough? guess x) (< (abs (- (square guess) x)) 0.001))

**Key:** (define (good-enough? guess x) (< (abs (- (square guess) x)) 0.001)) The source illustrates (define (good-enough? guess x) (< (abs.

<details><summary>Brief (verbatim)</summary>

- (define (good-enough? guess x) (< (abs (- (square guess) x)) 0.001))

</details>

<details><summary>Full source</summary>

(define ([[[[good-enough]]]]? guess x)
  (< ([[abs]] (- (square guess) x)) 0.001))

</details>

```scheme
(define (good-enough? guess x)
  (< (abs (- (square guess) x)) 0.001))
```

<!-- uri: book://sicp/ch1/sec1.1.8/p166 -->

## 1.1.8 · The intention of the author of

> [!summary] Takeaway
> The intention of the author of good-enough? is to determine if the square of the first argument is within a given tolerance of the second argument.

**Key:** The intention of the author of good-enough? is to determine if the square of the first argument is within a given tolerance of the second argument. We see that the author of good-enough? used the name guess to refer to the first argument and x to refer to the second argument.

<details><summary>Brief (verbatim)</summary>

- The intention of the author of good-enough? is to determine if the square of the first argument is within a given tolerance of the second argument.
- We see that the author of good-enough? used the name guess to refer to the first argument and x to refer to the second argument.

</details>

<details><summary>Full source</summary>

The intention of the author of [[[[good-enough]]]]? is to determine if the
square of the first argument is within a given tolerance of the second
argument.  We see that the author of [[[[good-enough]]]]? used the name guess to refer to the first argument and x to refer to the second
argument.  The argument of square is guess .  If the author of square used x (as above) to refer to that argument, we see that
the x in [[[[good-enough]]]]? must be a different x than the [[one]]
in square .  [[Running]] the procedure square must not affect the
value of x that is used by [[[[good-enough]]]]? , because that value of x may be needed by [[[[good-enough]]]]? after square is done
computing.

</details>

<!-- uri: book://sicp/ch1/sec1.1.8/p167 -->

## 1.1.8 · If the parameters were not local

> [!summary] Takeaway
> If the parameters were not local to the bodies of their respective procedures, then the parameter x in square could be confused with the parameter x in good-enough? , and the behavior of good-enough? would depend upon which version of square we used.

**Key:** If the parameters were not local to the bodies of their respective procedures, then the parameter x in square could be confused with the parameter x in good-enough? , and the behavior of good-enough? would depend upon which version of square we used. Thus, square would not be the black box we desired.

<details><summary>Brief (verbatim)</summary>

- If the parameters were not local to the bodies of their respective procedures, then the parameter x in square could be confused with the parameter x in good-enough? , and the behavior of good-enough? would depend upon which version of square we used.
- Thus, square would not be the black box we desired.

</details>

<details><summary>Full source</summary>

If the parameters were not local to the bodies of their respective [[procedures]],
then the parameter x in square could be confused with the
parameter x in [[[[good-enough]]]]? , and the behavior of [[[[good-enough]]]]? would depend upon which version of square we used.
Thus, square would not be the black box we desired.

</details>

<!-- uri: book://sicp/ch1/sec1.1.8/p168 -->

## 1.1.8 · A formal parameter of a procedure

> [!summary] Takeaway
> A formal parameter of a procedure has a very special role in the procedure definition, in that it doesn’t matter what name the formal parameter has.

**Key:** A formal parameter of a procedure has a very special role in the procedure definition, in that it doesn’t matter what name the formal parameter has. Such a name is called a bound variable , and we say that the procedure definition binds its formal parameters.

<details><summary>Brief (verbatim)</summary>

- A formal parameter of a procedure has a very special role in the procedure definition, in that it doesn’t matter what name the formal parameter has.
- Such a name is called a bound variable , and we say that the procedure definition binds its formal parameters.

</details>

<details><summary>Full source</summary>

A formal parameter of a procedure has a very special role in the procedure
definition, in that it doesn’t matter what name the formal parameter has.  Such
a name is called a bound variable , and we say that the procedure
definition binds its formal parameters.  The meaning of a procedure
definition is unchanged if a bound variable is consistently renamed throughout
the definition. 26 If a variable is not bound, we say that it is free .
The set of expressions for which a binding defines a name is called the scope of that name.  In a procedure definition, the bound variables
declared as the formal parameters of the procedure have the body of the
procedure as their scope.

</details>

<!-- uri: book://sicp/ch1/sec1.1.8/p169 -->

## 1.1.8 · In the definition of good-enough? above

> [!summary] Takeaway
> In the definition of good-enough? above, guess and x are bound variables but < , - , abs , and square are free.

**Key:** In the definition of good-enough? above, guess and x are bound variables but < , - , abs , and square are free. The meaning of good-enough? should be independent of the names we choose for guess and x so long as they are distinct and different from < , - , abs , and square .

<details><summary>Brief (verbatim)</summary>

- In the definition of good-enough? above, guess and x are bound variables but < , - , abs , and square are free.
- The meaning of good-enough? should be independent of the names we choose for guess and x so long as they are distinct and different from < , - , abs , and square .

</details>

<details><summary>Full source</summary>

In the definition of [[[[good-enough]]]]? above, guess and x [[are]]
bound variables [[but]] < , - , [[abs]] , and square [[are]] free.
The meaning of [[[[good-enough]]]]? should be independent of the names we choose
for guess and x so long as they [[are]] distinct and different from < , - , [[abs]] , and square .  (If we renamed guess to [[abs]] we would have introduced a bug by capturing the
variable [[abs]] .  It would have changed from free to bound.)  The meaning
of [[[[good-enough]]]]? is not independent of the names of its free variables,
however.  It surely depends upon the fact (external to this definition) that
the symbol [[abs]] names a procedure for computing the absolute value of a
number. [[[[Good-enough]]]]? will compute a different function if we substitute cos for [[abs]] in its definition.

</details>

<!-- uri: book://sicp/ch1/sec1.1.8/p170 -->

## 1.1.8 · We have one kind of name

> [!summary] Takeaway
> We have one kind of name isolation available to us so far: The formal parameters of a procedure are local to the body of the procedure.

**Key:** We have one kind of name isolation available to us so far: The formal parameters of a procedure are local to the body of the procedure. The square-root program illustrates another way in which we would like to control the use of names.

<details><summary>Brief (verbatim)</summary>

- We have one kind of name isolation available to us so far: The formal parameters of a procedure are local to the body of the procedure.
- The square-root program illustrates another way in which we would like to control the use of names.

</details>

<details><summary>Full source</summary>

We have [[one]] kind of name isolation available to us so far: The formal
parameters of a procedure [[are]] local to the body of the procedure.  The
square-root program illustrates [[another]] way in which we would like to control
the [[use]] of names.  The existing program consists of separate [[procedures]]:

</details>

<!-- uri: book://sicp/ch1/sec1.1.8/p171 -->

## 1.1.8 · (define (sqrt x) (sqrt-iter 1.0 x))

> [!summary] Takeaway
> (define (sqrt x) (sqrt-iter 1.0 x)) (define (sqrt-iter guess x) (if (good-enough? guess x) guess (sqrt-iter (improve guess x) x))) (define (good-enough? guess x) (< (abs (- (square guess) x)) 0.001)) (define (improve guess x) (average guess (/ x guess)))

**Key:** (define (sqrt x) (sqrt-iter 1.0 x)) (define (sqrt-iter guess x) (if (good-enough? guess x) guess (sqrt-iter (improve guess x) x))) (define (good-enough? guess x) (< (abs (- (square guess) x)) 0.001)) (define (improve guess x) (average guess (/ x guess))) The source illustrates (define (sqrt x) (sqrt-iter 1.0 x)).

<details><summary>Brief (verbatim)</summary>

- (define (sqrt x) (sqrt-iter 1.0 x)) (define (sqrt-iter guess x) (if (good-enough? guess x) guess (sqrt-iter (improve guess x) x))) (define (good-enough? guess x) (< (abs (- (square guess) x)) 0.001)) (define (improve guess x) (average guess (/ x guess)))

</details>

<details><summary>Full source</summary>

(define ([[sqrt]] x) 
  ([[[[[[sqrt]]-iter]]]] 1.0 x))

(define ([[[[[[sqrt]]-iter]]]] guess x)
  (if ([[[[good-enough]]]]? guess x)
      guess
      ([[[[[[sqrt]]-iter]]]] (improve guess x) x)))

(define ([[[[good-enough]]]]? guess x)
  (< ([[abs]] (- (square guess) x)) 0.001))

(define (improve guess x)
  (average guess (/ x guess)))

</details>

```scheme
(define (sqrt x) 
  (sqrt-iter 1.0 x))

(define (sqrt-iter guess x)
  (if (good-enough? guess x)
      guess
      (sqrt-iter (improve guess x) x)))

(define (good-enough? guess x)
  (< (abs (- (square guess) x)) 0.001))

(define (improve guess x)
  (average guess (/ x guess)))
```

<!-- uri: book://sicp/ch1/sec1.1.8/p172 -->

## 1.1.8 · The problem with this program is

> [!summary] Takeaway
> The problem with this program is that the only procedure that is important to users of sqrt is sqrt .

**Key:** The problem with this program is that the only procedure that is important to users of sqrt is sqrt . The other procedures ( sqrt-iter , good-enough? , and improve ) only clutter up their minds.

<details><summary>Brief (verbatim)</summary>

- The problem with this program is that the only procedure that is important to users of sqrt is sqrt .
- The other procedures ( sqrt-iter , good-enough? , and improve ) only clutter up their minds.

</details>

<details><summary>Full source</summary>

The problem with this program is that the only procedure that is important to
users of [[sqrt]] is [[sqrt]] .  The other [[procedures]] ( [[[[[[sqrt]]-iter]]]] , [[[[good-enough]]]]? , and improve ) only clutter up their minds.  They may
not define [[any]] other procedure called [[[[good-enough]]]]? as part of [[another]]
program to work together with the square-root program, because [[sqrt]] needs it.  The problem is especially severe in the construction of large
systems by many separate programmers.  For example, in the construction of a
large library of numerical [[procedures]], many numerical functions [[are]] computed as
successive approximations and thus might have [[procedures]] named [[[[good-enough]]]]? and improve as auxiliary [[procedures]].  We would like
to localize the subprocedures, hiding them inside [[sqrt]] so that [[sqrt]] could coexist with other successive approximations, each having its
own private [[[[good-enough]]]]? procedure.  To make this possible, we allow a
procedure to have internal definitions that [[are]] local to that procedure.  For
example, in the square-root problem we can write

</details>

<!-- uri: book://sicp/ch1/sec1.1.8/p173 -->

## 1.1.8 · (define (sqrt x) (define (good-enough? guess

> [!summary] Takeaway
> (define (sqrt x) (define (good-enough? guess x) (< (abs (- (square guess) x)) 0.001)) (define (improve guess x) (average guess (/ x guess))) (define (sqrt-iter guess x) (if (good-enough? guess x) guess (sqrt-iter (improve guess x) x))) (sqrt-iter 1.0 x))

**Key:** (define (sqrt x) (define (good-enough? guess x) (< (abs (- (square guess) x)) 0.001)) (define (improve guess x) (average guess (/ x guess))) (define (sqrt-iter guess x) (if (good-enough? guess x) guess (sqrt-iter (improve guess x) x))) (sqrt-iter 1.0 x)) The source illustrates (define (sqrt x) (define (good-enough? guess.

<details><summary>Brief (verbatim)</summary>

- (define (sqrt x) (define (good-enough? guess x) (< (abs (- (square guess) x)) 0.001)) (define (improve guess x) (average guess (/ x guess))) (define (sqrt-iter guess x) (if (good-enough? guess x) guess (sqrt-iter (improve guess x) x))) (sqrt-iter 1.0 x))

</details>

<details><summary>Full source</summary>

(define ([[sqrt]] x)
  (define ([[[[good-enough]]]]? guess x)
    (< ([[abs]] (- (square guess) x)) 0.001))
  (define (improve guess x)
    (average guess (/ x guess)))
  (define ([[[[[[sqrt]]-iter]]]] guess x)
    (if ([[[[good-enough]]]]? guess x)
        guess
        ([[[[[[sqrt]]-iter]]]] (improve guess x) x)))
  ([[[[[[sqrt]]-iter]]]] 1.0 x))

</details>

```scheme
(define (sqrt x)
  (define (good-enough? guess x)
    (< (abs (- (square guess) x)) 0.001))
  (define (improve guess x)
    (average guess (/ x guess)))
  (define (sqrt-iter guess x)
    (if (good-enough? guess x)
        guess
        (sqrt-iter (improve guess x) x)))
  (sqrt-iter 1.0 x))
```

<!-- uri: book://sicp/ch1/sec1.1.8/p174 -->

## 1.1.8 · Such nesting of definitions, called block

> [!summary] Takeaway
> Such nesting of definitions, called block structure , is basically the right solution to the simplest name-packaging problem.

**Key:** Such nesting of definitions, called block structure , is basically the right solution to the simplest name-packaging problem. But there is a better idea lurking here.

<details><summary>Brief (verbatim)</summary>

- Such nesting of definitions, called block structure , is basically the right solution to the simplest name-packaging problem.
- But there is a better idea lurking here.

</details>

<details><summary>Full source</summary>

Such nesting of definitions, called block structure , is basically the
right solution to the simplest name-packaging problem.  [[But]] there is a better
idea lurking [[here]].  In addition to internalizing the definitions of the
auxiliary [[procedures]], we can simplify them.  Since x is bound in the
definition of [[sqrt]] , the [[procedures]] [[[[good-enough]]]]? , improve ,
and [[[[[[sqrt]]-iter]]]] , which [[are]] defined internally to [[sqrt]] , [[are]] in the
scope of x .  Thus, it is not necessary to pass x explicitly to
each of these [[procedures]].  [[Instead]], we allow x to be a free variable in
the internal definitions, as shown below. Then x gets its value from the
argument with which the enclosing procedure [[sqrt]] is called.  This
discipline is called lexical scoping . 27

</details>

<!-- uri: book://sicp/ch1/sec1.1.8/p175 -->

## 1.1.8 · (define (sqrt x) (define (good-enough? guess)

> [!summary] Takeaway
> (define (sqrt x) (define (good-enough? guess) (< (abs (- (square guess) x)) 0.001)) (define (improve guess) (average guess (/ x guess))) (define (sqrt-iter guess) (if (good-enough? guess) guess (sqrt-iter (improve guess)))) (sqrt-iter 1.0))

**Key:** (define (sqrt x) (define (good-enough? guess) (< (abs (- (square guess) x)) 0.001)) (define (improve guess) (average guess (/ x guess))) (define (sqrt-iter guess) (if (good-enough? guess) guess (sqrt-iter (improve guess)))) (sqrt-iter 1.0)) The source illustrates (define (sqrt x) (define (good-enough? guess).

<details><summary>Brief (verbatim)</summary>

- (define (sqrt x) (define (good-enough? guess) (< (abs (- (square guess) x)) 0.001)) (define (improve guess) (average guess (/ x guess))) (define (sqrt-iter guess) (if (good-enough? guess) guess (sqrt-iter (improve guess)))) (sqrt-iter 1.0))

</details>

<details><summary>Full source</summary>

(define ([[sqrt]] x)
  (define ([[[[good-enough]]]]? guess)
    (< ([[abs]] (- (square guess) x)) 0.001))
  (define (improve guess)
    (average guess (/ x guess)))
  (define ([[[[[[sqrt]]-iter]]]] guess)
    (if ([[[[good-enough]]]]? guess)
        guess
        ([[[[[[sqrt]]-iter]]]] (improve guess))))
  ([[[[[[sqrt]]-iter]]]] 1.0))

</details>

```scheme
(define (sqrt x)
  (define (good-enough? guess)
    (< (abs (- (square guess) x)) 0.001))
  (define (improve guess)
    (average guess (/ x guess)))
  (define (sqrt-iter guess)
    (if (good-enough? guess)
        guess
        (sqrt-iter (improve guess))))
  (sqrt-iter 1.0))
```

<!-- uri: book://sicp/ch1/sec1.1.8/p176 -->

## 1.1.8 · We will use block structure extensively

> [!summary] Takeaway
> We will use block structure extensively to help us break up large programs into tractable pieces.

**Key:** We will use block structure extensively to help us break up large programs into tractable pieces. 28 The idea of block structure originated with the programming language Algol 60.

<details><summary>Brief (verbatim)</summary>

- We will use block structure extensively to help us break up large programs into tractable pieces.
- 28 The idea of block structure originated with the programming language Algol 60.

</details>

<details><summary>Full source</summary>

We will [[use]] block structure extensively to help us break up large
programs into tractable pieces. 28 The idea of block structure originated with the programming language
Algol 60. It appears in most advanced programming languages and is an
important tool for helping to organize the construction of large
programs.

</details>

<!-- uri: book://sicp/ch1/sec1.1.8/p177 -->

## 1.1.8 · Footnotes 4 The characterization of numbers

> [!summary] Takeaway
> Footnotes 4 The characterization of numbers as “simple data” is a barefaced bluff.

**Key:** Footnotes 4 The characterization of numbers as “simple data” is a barefaced bluff. In fact, the treatment of numbers is one of the trickiest and most confusing aspects of any programming language.

<details><summary>Brief (verbatim)</summary>

- Footnotes 4 The characterization of numbers as “simple data” is a barefaced bluff.
- In fact, the treatment of numbers is one of the trickiest and most confusing aspects of any programming language.

</details>

<details><summary>Full source</summary>

Footnotes 4 The characterization of
numbers as “simple data” is a barefaced bluff.  In fact, the treatment of
numbers is [[one]] of the trickiest and most confusing aspects of [[any]] programming
language.  Some typical issues involved [[are]] these: Some computer systems
distinguish integers , such as 2, from real numbers , such as
2.71.  Is the real number 2.00 different from the integer 2?  [[Are]] the
arithmetic operations used for integers the same as the operations used for
real numbers?  [[Does]] 6 divided by 2 produce 3, or 3.0?  [[How]] large a number can
we represent?  [[How]] many decimal places of accuracy can we represent?  Is the
range of integers the same as the range of real numbers?  Above and beyond
these questions, of course, lies a collection of issues concerning roundoff and
truncation errors—the entire science of numerical analysis.  Since our focus
in this book is on large-scale program [[design]] rather than on numerical
techniques, we [[are]] going to ignore these problems.  The numerical examples in
this chapter will exhibit the usual roundoff behavior that [[one]] observes when
using arithmetic operations that preserve a limited number of decimal places of
accuracy in noninteger operations. 5 Throughout this book, when
we wish to emphasize the distinction between the input typed by the user and
the response printed by the interpreter, we will show the latter in slanted
characters. 6 [[Lisp]] systems typically provide features to aid the user in
formatting expressions.  Two especially useful features [[are]] [[one]] that
automatically indents to the proper [[pretty-print]] position whenever a new line
is started and [[one]] that highlights the matching left parenthesis whenever a
right parenthesis is typed. 7 [[Lisp]] obeys the
convention that every expression has a value. This convention, together with
the old reputation of [[Lisp]] as an inefficient language, is the source of the
quip by [[Alan Perlis]] (paraphrasing Oscar Wilde) that “[[Lisp]] programmers know the
value of everything [[but]] the cost of nothing.” 8 In this book, we do not show the interpreter’s response
to evaluating definitions, since this is highly implementation-dependent. 9 Chapter 3 will show that this notion of
environment is crucial, both for understanding [[how]] the interpreter works and
for implementing interpreters. 10 It may seem strange that
the evaluation rule says, as part of the first step, that we should [[evaluate]]
the leftmost element of a combination, since at this point that can only be an
operator such as + or * representing a [[built-in]] primitive
procedure such as addition or multiplication.  We will see later that it is
useful to be able to work with combinations whose operators [[are]] themselves
[[compound]] expressions. 11 Special syntactic forms that [[are]] simply convenient
alternative surface structures for things that can be written in more uniform
ways [[are]] sometimes called syntactic sugar , to [[use]] a phrase coined by
Peter Landin.  In comparison with users of other languages, [[Lisp]] programmers,
as a rule, [[are]] less concerned with matters of syntax.  (By contrast, examine
[[any]] [[Pascal]] manual and notice [[how]] much of it is devoted to descriptions of
syntax.)  This disdain for syntax is due partly to the flexibility of [[Lisp]],
which makes it easy to change surface syntax, and partly to the observation
that many “convenient” syntactic constructs, which make the language less
uniform, end up causing more trouble than they [[are]] worth when programs become
large and complex.  In the words of [[Alan Perlis]], “Syntactic sugar causes
cancer of the semicolon.” 12 Observe that there [[are]] two different operations being
combined [[here]]: we [[are]] creating the procedure, and we [[are]] giving it the name square .  It is possible, [[indeed]] important, to be able to separate these
two notions—to create [[procedures]] without naming them, and to give names to
[[procedures]] that have already been created.  We will see [[how]] to do this in 1.3.2 . 13 Throughout this book, we will describe the general
syntax of expressions by using italic symbols delimited by angle
brackets—e.g., ⟨ name ⟩ —to denote the “slots” in the expression to be
filled in when such an expression is actually used. 14 More generally, the body of the procedure can be a
sequence of expressions.  In this case, the interpreter evaluates each
expression in the sequence in turn and returns the value of the final
expression as the value of the procedure application. 15 [[Despite]] the simplicity of the substitution idea, it turns
out to be surprisingly complicated to give a rigorous mathematical definition
of the substitution process.  The problem arises from the possibility of
confusion between the names used for the formal parameters of a procedure and
the (possibly identical) names used in the expressions to which the procedure
may be applied.  [[Indeed]], there is a long history of erroneous definitions of substitution in the literature of logic and programming semantics.
See Stoy 1977 for a careful discussion of substitution. 16 In Chapter 3 we will introduce stream processing , which is a way of handling apparently “infinite”
data structures by incorporating a limited form of [[normal-order]] evaluation.  In 4.2 we will modify the [[Scheme]] interpreter to produce a
[[normal-order]] variant of [[Scheme]]. 17 “[[Interpreted]] as either true or false” means
this: In [[Scheme]], there [[are]] two distinguished values that [[are]] denoted by the
constants #t and #f .  When the interpreter checks a predicate’s
value, it interprets #f as false.  [[Any]] other value is treated as true.
(Thus, providing #t is logically unnecessary, [[but]] it is convenient.)  In
this book we will [[use]] names true and false , which [[are]] associated
with the values #t and #f respectively. 18 [[Abs]] also uses the “minus” operator - ,
which, when used with a single operand, as in (- x) , indicates
negation. 19 A minor difference between if and cond is
that the ⟨ e ⟩ part of each cond clause may be a sequence of
expressions.  If the corresponding ⟨ p ⟩ is found to be true, the
expressions ⟨ e ⟩ [[are]] evaluated in sequence and the value of the final
expression in the sequence is returned as the value of the cond .  In an if expression, however, the ⟨ consequent ⟩ and ⟨ alternative ⟩ must be single expressions. 20 [[Declarative]]
and imperative descriptions [[are]] intimately related, as [[indeed]] [[are]] mathematics
and computer science.  For instance, to say that the answer produced by a
program is “correct” is to make a [[declarative]] statement about the program.
There is a large amount of research aimed at establishing techniques for
proving that programs [[are]] correct, and much of the technical difficulty of this
subject has to do with negotiating the transition between imperative statements
(from which programs [[are]] constructed) and [[declarative]] statements (which can be
used to deduce things).  In a related vein, an important current area in
programming-language [[design]] is the exploration of so-called very [[high-level]]
languages, in which [[one]] actually programs in terms of [[declarative]] statements.
The idea is to make interpreters sophisticated enough so that, given “what
is” knowledge specified by the programmer, they can generate “[[how]] to”
knowledge automatically.  This cannot be done in general, [[but]] there [[are]]
important areas where progress has been made.  We shall revisit this idea in Chapter 4 . 21 This square-root algorithm
is actually a special case of [[Newton]]’s method, which is a general technique for
finding roots of equations.  The square-root algorithm itself was developed by
[[Heron]] of [[Alexandria]] in the first century A.D. We will see [[how]] to
express the general [[Newton]]’s method as a [[Lisp]] procedure in 1.3.4 . 22 We will usually give predicates
names ending with question marks, to help us remember that they [[are]] predicates.
This is just a stylistic convention.  As far as the interpreter is concerned,
the question mark is just an ordinary character. 23 Observe that we express our
initial guess as 1.0 rather than 1.  This would not make [[any]] difference in many
[[Lisp]] implementations. [[MIT [[Scheme]]]], however, distinguishes between
exact integers and decimal values, and dividing two integers produces a
rational number rather than a decimal.  For example, dividing 10 by 6 yields
5/3, while dividing 10.0 by 6.0 yields 1.6666666666666667.  (We will learn [[how]]
to implement arithmetic on rational numbers in 2.1.1 .)  If we
start with an initial guess of 1 in our square-root program, and x is an
exact integer, all subsequent values produced in the square-root computation
will be rational numbers rather than decimals.  Mixed operations on rational
numbers and decimals always yield decimals, so starting with an initial guess
of 1.0 forces all subsequent values to be decimals. 24 Readers
who [[are]] worried about the efficiency issues involved in using procedure calls
to implement iteration should note the remarks on “tail recursion” in 1.2.1 . 25 It is not [[even]]
clear which of these [[procedures]] is a more efficient implementation.  This
depends upon the hardware available.  There [[are]] machines for which the
“obvious” implementation is the less efficient [[one]].  Consider a machine that
has extensive tables of logarithms and antilogarithms stored in a very
efficient manner. 26 The concept of consistent renaming is actually subtle
and difficult to define formally.  Famous logicians have made embarrassing
errors [[here]]. 27 Lexical scoping dictates 
that free variables in a procedure [[are]] taken to refer to bindings made by enclosing 
procedure definitions; that is, they [[are]] looked up in the environment in which the
procedure was defined. We will see [[how]] this works in detail in chapter 3 when we study 
environments and the detailed behavior of the interpreter. 28 Embedded definitions must come
first in a procedure body. The management is not responsible for the
consequences of [[running]] programs that intertwine definition and [[use]].

</details>

<!-- uri: book://sicp/ch1/sec1.1.8/p178 -->

## 1.1.8 · 4 The characterization of numbers as

> [!summary] Takeaway
> 4 The characterization of numbers as “simple data” is a barefaced bluff.

**Key:** 4 The characterization of numbers as “simple data” is a barefaced bluff. In fact, the treatment of numbers is one of the trickiest and most confusing aspects of any programming language.

<details><summary>Brief (verbatim)</summary>

- 4 The characterization of numbers as “simple data” is a barefaced bluff.
- In fact, the treatment of numbers is one of the trickiest and most confusing aspects of any programming language.

</details>

<details><summary>Full source</summary>

4 The characterization of
numbers as “simple data” is a barefaced bluff.  In fact, the treatment of
numbers is [[one]] of the trickiest and most confusing aspects of [[any]] programming
language.  Some typical issues involved [[are]] these: Some computer systems
distinguish integers , such as 2, from real numbers , such as
2.71.  Is the real number 2.00 different from the integer 2?  [[Are]] the
arithmetic operations used for integers the same as the operations used for
real numbers?  [[Does]] 6 divided by 2 produce 3, or 3.0?  [[How]] large a number can
we represent?  [[How]] many decimal places of accuracy can we represent?  Is the
range of integers the same as the range of real numbers?  Above and beyond
these questions, of course, lies a collection of issues concerning roundoff and
truncation errors—the entire science of numerical analysis.  Since our focus
in this book is on large-scale program [[design]] rather than on numerical
techniques, we [[are]] going to ignore these problems.  The numerical examples in
this chapter will exhibit the usual roundoff behavior that [[one]] observes when
using arithmetic operations that preserve a limited number of decimal places of
accuracy in noninteger operations.

</details>

<!-- uri: book://sicp/ch1/sec1.1.8/p179 -->

## 1.1.8 · 5 Throughout this book, when we

> [!summary] Takeaway
> 5 Throughout this book, when we wish to emphasize the distinction between the input typed by the user and the response printed by the interpreter, we will show the latter in slanted characters.

**Key:** 5 Throughout this book, when we wish to emphasize the distinction between the input typed by the user and the response printed by the interpreter, we will show the latter in slanted characters. The source illustrates 5 throughout this book, when we.

<details><summary>Brief (verbatim)</summary>

- 5 Throughout this book, when we wish to emphasize the distinction between the input typed by the user and the response printed by the interpreter, we will show the latter in slanted characters.

</details>

<details><summary>Full source</summary>

5 Throughout this book, when
we wish to emphasize the distinction between the input typed by the user and
the response printed by the interpreter, we will show the latter in slanted
characters.

</details>

<!-- uri: book://sicp/ch1/sec1.1.8/p180 -->

## 1.1.8 · 6 Lisp systems typically provide features

> [!summary] Takeaway
> 6 Lisp systems typically provide features to aid the user in formatting expressions.

**Key:** 6 Lisp systems typically provide features to aid the user in formatting expressions. Two especially useful features are one that automatically indents to the proper pretty-print position whenever a new line is started and one that highlights the matching left parenthesis whenever a right parenthesis is typed.

<details><summary>Brief (verbatim)</summary>

- 6 Lisp systems typically provide features to aid the user in formatting expressions.
- Two especially useful features are one that automatically indents to the proper pretty-print position whenever a new line is started and one that highlights the matching left parenthesis whenever a right parenthesis is typed.

</details>

<details><summary>Full source</summary>

6 [[Lisp]] systems typically provide features to aid the user in
formatting expressions.  Two especially useful features [[are]] [[one]] that
automatically indents to the proper [[pretty-print]] position whenever a new line
is started and [[one]] that highlights the matching left parenthesis whenever a
right parenthesis is typed.

</details>

<!-- uri: book://sicp/ch1/sec1.1.8/p181 -->

## 1.1.8 · 7 Lisp obeys the convention that

> [!summary] Takeaway
> 7 Lisp obeys the convention that every expression has a value.

**Key:** 7 Lisp obeys the convention that every expression has a value. This convention, together with the old reputation of Lisp as an inefficient language, is the source of the quip by Alan Perlis (paraphrasing Oscar Wilde) that “Lisp programmers know the value of everything but the cost of nothing.”

<details><summary>Brief (verbatim)</summary>

- 7 Lisp obeys the convention that every expression has a value.
- This convention, together with the old reputation of Lisp as an inefficient language, is the source of the quip by Alan Perlis (paraphrasing Oscar Wilde) that “Lisp programmers know the value of everything but the cost of nothing.”

</details>

<details><summary>Full source</summary>

7 [[Lisp]] obeys the
convention that every expression has a value. This convention, together with
the old reputation of [[Lisp]] as an inefficient language, is the source of the
quip by [[Alan Perlis]] (paraphrasing Oscar Wilde) that “[[Lisp]] programmers know the
value of everything [[but]] the cost of nothing.”

</details>

<!-- uri: book://sicp/ch1/sec1.1.8/p182 -->

## 1.1.8 · 8 In this book, we do

> [!summary] Takeaway
> 8 In this book, we do not show the interpreter’s response to evaluating definitions, since this is highly implementation-dependent.

**Key:** 8 In this book, we do not show the interpreter’s response to evaluating definitions, since this is highly implementation-dependent. The source illustrates 8 in this book, we do.

<details><summary>Brief (verbatim)</summary>

- 8 In this book, we do not show the interpreter’s response to evaluating definitions, since this is highly implementation-dependent.

</details>

<details><summary>Full source</summary>

8 In this book, we do not show the interpreter’s response
to evaluating definitions, since this is highly implementation-dependent.

</details>

<!-- uri: book://sicp/ch1/sec1.1.8/p183 -->

## 1.1.8 · 9 Chapter 3 will show that

> [!summary] Takeaway
> 9 Chapter 3 will show that this notion of environment is crucial, both for understanding how the interpreter works and for implementing interpreters.

**Key:** 9 Chapter 3 will show that this notion of environment is crucial, both for understanding how the interpreter works and for implementing interpreters. The source illustrates 9 chapter 3 will show that.

<details><summary>Brief (verbatim)</summary>

- 9 Chapter 3 will show that this notion of environment is crucial, both for understanding how the interpreter works and for implementing interpreters.

</details>

<details><summary>Full source</summary>

9 Chapter 3 will show that this notion of
environment is crucial, both for understanding [[how]] the interpreter works and
for implementing interpreters.

</details>

<!-- uri: book://sicp/ch1/sec1.1.8/p184 -->

## 1.1.8 · 10 It may seem strange that

> [!summary] Takeaway
> 10 It may seem strange that the evaluation rule says, as part of the first step, that we should evaluate the leftmost element of a combination, since at this point that can only be an operator such as + or * representing a built-in primitive procedure such as addition or multiplication.

**Key:** 10 It may seem strange that the evaluation rule says, as part of the first step, that we should evaluate the leftmost element of a combination, since at this point that can only be an operator such as + or * representing a built-in primitive procedure such as addition or multiplication. We will see later that it is useful to be able to work with combinations whose operators are themselves compound expressions.

<details><summary>Brief (verbatim)</summary>

- 10 It may seem strange that the evaluation rule says, as part of the first step, that we should evaluate the leftmost element of a combination, since at this point that can only be an operator such as + or * representing a built-in primitive procedure such as addition or multiplication.
- We will see later that it is useful to be able to work with combinations whose operators are themselves compound expressions.

</details>

<details><summary>Full source</summary>

10 It may seem strange that
the evaluation rule says, as part of the first step, that we should [[evaluate]]
the leftmost element of a combination, since at this point that can only be an
operator such as + or * representing a [[built-in]] primitive
procedure such as addition or multiplication.  We will see later that it is
useful to be able to work with combinations whose operators [[are]] themselves
[[compound]] expressions.

</details>

<!-- uri: book://sicp/ch1/sec1.1.8/p185 -->

## 1.1.8 · 11 Special syntactic forms that are

> [!summary] Takeaway
> 11 Special syntactic forms that are simply convenient alternative surface structures for things that can be written in more uniform ways are sometimes called syntactic sugar , to use a phrase coined by Peter Landin.

**Key:** 11 Special syntactic forms that are simply convenient alternative surface structures for things that can be written in more uniform ways are sometimes called syntactic sugar , to use a phrase coined by Peter Landin. In comparison with users of other languages, Lisp programmers, as a rule, are less concerned with matters of syntax.

<details><summary>Brief (verbatim)</summary>

- 11 Special syntactic forms that are simply convenient alternative surface structures for things that can be written in more uniform ways are sometimes called syntactic sugar , to use a phrase coined by Peter Landin.
- In comparison with users of other languages, Lisp programmers, as a rule, are less concerned with matters of syntax.

</details>

<details><summary>Full source</summary>

11 Special syntactic forms that [[are]] simply convenient
alternative surface structures for things that can be written in more uniform
ways [[are]] sometimes called syntactic sugar , to [[use]] a phrase coined by
Peter Landin.  In comparison with users of other languages, [[Lisp]] programmers,
as a rule, [[are]] less concerned with matters of syntax.  (By contrast, examine
[[any]] [[Pascal]] manual and notice [[how]] much of it is devoted to descriptions of
syntax.)  This disdain for syntax is due partly to the flexibility of [[Lisp]],
which makes it easy to change surface syntax, and partly to the observation
that many “convenient” syntactic constructs, which make the language less
uniform, end up causing more trouble than they [[are]] worth when programs become
large and complex.  In the words of [[Alan Perlis]], “Syntactic sugar causes
cancer of the semicolon.”

</details>

<!-- uri: book://sicp/ch1/sec1.1.8/p186 -->

## 1.1.8 · 12 Observe that there are two

> [!summary] Takeaway
> 12 Observe that there are two different operations being combined here: we are creating the procedure, and we are giving it the name square .

**Key:** 12 Observe that there are two different operations being combined here: we are creating the procedure, and we are giving it the name square . It is possible, indeed important, to be able to separate these two notions—to create procedures without naming them, and to give names to procedures that have already been created.

<details><summary>Brief (verbatim)</summary>

- 12 Observe that there are two different operations being combined here: we are creating the procedure, and we are giving it the name square .
- It is possible, indeed important, to be able to separate these two notions—to create procedures without naming them, and to give names to procedures that have already been created.

</details>

<details><summary>Full source</summary>

12 Observe that there [[are]] two different operations being
combined [[here]]: we [[are]] creating the procedure, and we [[are]] giving it the name square .  It is possible, [[indeed]] important, to be able to separate these
two notions—to create [[procedures]] without naming them, and to give names to
[[procedures]] that have already been created.  We will see [[how]] to do this in 1.3.2 .

</details>

<!-- uri: book://sicp/ch1/sec1.1.8/p187 -->

## 1.1.8 · 13 Throughout this book, we will

> [!summary] Takeaway
> 13 Throughout this book, we will describe the general syntax of expressions by using italic symbols delimited by angle brackets—e.g., ⟨ name ⟩ —to denote the “slots” in the expression to be filled in when such an expression is actually used.

**Key:** 13 Throughout this book, we will describe the general syntax of expressions by using italic symbols delimited by angle brackets—e.g., ⟨ name ⟩ —to denote the “slots” in the expression to be filled in when such an expression is actually used. The source illustrates 13 throughout this book, we will.

<details><summary>Brief (verbatim)</summary>

- 13 Throughout this book, we will describe the general syntax of expressions by using italic symbols delimited by angle brackets—e.g., ⟨ name ⟩ —to denote the “slots” in the expression to be filled in when such an expression is actually used.

</details>

<details><summary>Full source</summary>

13 Throughout this book, we will describe the general
syntax of expressions by using italic symbols delimited by angle
brackets—e.g., ⟨ name ⟩ —to denote the “slots” in the expression to be
filled in when such an expression is actually used.

</details>

<!-- uri: book://sicp/ch1/sec1.1.8/p188 -->

## 1.1.8 · 14 More generally, the body of

> [!summary] Takeaway
> 14 More generally, the body of the procedure can be a sequence of expressions.

**Key:** 14 More generally, the body of the procedure can be a sequence of expressions. In this case, the interpreter evaluates each expression in the sequence in turn and returns the value of the final expression as the value of the procedure application.

<details><summary>Brief (verbatim)</summary>

- 14 More generally, the body of the procedure can be a sequence of expressions.
- In this case, the interpreter evaluates each expression in the sequence in turn and returns the value of the final expression as the value of the procedure application.

</details>

<details><summary>Full source</summary>

14 More generally, the body of the procedure can be a
sequence of expressions.  In this case, the interpreter evaluates each
expression in the sequence in turn and returns the value of the final
expression as the value of the procedure application.

</details>

<!-- uri: book://sicp/ch1/sec1.1.8/p189 -->

## 1.1.8 · 15 Despite the simplicity of the

> [!summary] Takeaway
> 15 Despite the simplicity of the substitution idea, it turns out to be surprisingly complicated to give a rigorous mathematical definition of the substitution process.

**Key:** 15 Despite the simplicity of the substitution idea, it turns out to be surprisingly complicated to give a rigorous mathematical definition of the substitution process. The problem arises from the possibility of confusion between the names used for the formal parameters of a procedure and the (possibly identical) names used in the expressions to which the procedure may be applied.

<details><summary>Brief (verbatim)</summary>

- 15 Despite the simplicity of the substitution idea, it turns out to be surprisingly complicated to give a rigorous mathematical definition of the substitution process.
- The problem arises from the possibility of confusion between the names used for the formal parameters of a procedure and the (possibly identical) names used in the expressions to which the procedure may be applied.

</details>

<details><summary>Full source</summary>

15 [[Despite]] the simplicity of the substitution idea, it turns
out to be surprisingly complicated to give a rigorous mathematical definition
of the substitution process.  The problem arises from the possibility of
confusion between the names used for the formal parameters of a procedure and
the (possibly identical) names used in the expressions to which the procedure
may be applied.  [[Indeed]], there is a long history of erroneous definitions of substitution in the literature of logic and programming semantics.
See Stoy 1977 for a careful discussion of substitution.

</details>

<!-- uri: book://sicp/ch1/sec1.1.8/p190 -->

## 1.1.8 · 16 In Chapter 3 we will

> [!summary] Takeaway
> 16 In Chapter 3 we will introduce stream processing , which is a way of handling apparently “infinite” data structures by incorporating a limited form of normal-order evaluation.

**Key:** 16 In Chapter 3 we will introduce stream processing , which is a way of handling apparently “infinite” data structures by incorporating a limited form of normal-order evaluation. In 4.2 we will modify the Scheme interpreter to produce a normal-order variant of Scheme.

<details><summary>Brief (verbatim)</summary>

- 16 In Chapter 3 we will introduce stream processing , which is a way of handling apparently “infinite” data structures by incorporating a limited form of normal-order evaluation.
- In 4.2 we will modify the Scheme interpreter to produce a normal-order variant of Scheme.

</details>

<details><summary>Full source</summary>

16 In Chapter 3 we will introduce stream processing , which is a way of handling apparently “infinite”
data structures by incorporating a limited form of [[normal-order]] evaluation.  In 4.2 we will modify the [[Scheme]] interpreter to produce a
[[normal-order]] variant of [[Scheme]].

</details>

<!-- uri: book://sicp/ch1/sec1.1.8/p191 -->

## 1.1.8 · 17 “Interpreted as either true or

> [!summary] Takeaway
> 17 “Interpreted as either true or false” means this: In Scheme, there are two distinguished values that are denoted by the constants #t and #f .

**Key:** 17 “Interpreted as either true or false” means this: In Scheme, there are two distinguished values that are denoted by the constants #t and #f . When the interpreter checks a predicate’s value, it interprets #f as false.

<details><summary>Brief (verbatim)</summary>

- 17 “Interpreted as either true or false” means this: In Scheme, there are two distinguished values that are denoted by the constants #t and #f .
- When the interpreter checks a predicate’s value, it interprets #f as false.

</details>

<details><summary>Full source</summary>

17 “[[Interpreted]] as either true or false” means
this: In [[Scheme]], there [[are]] two distinguished values that [[are]] denoted by the
constants #t and #f .  When the interpreter checks a predicate’s
value, it interprets #f as false.  [[Any]] other value is treated as true.
(Thus, providing #t is logically unnecessary, [[but]] it is convenient.)  In
this book we will [[use]] names true and false , which [[are]] associated
with the values #t and #f respectively.

</details>

<!-- uri: book://sicp/ch1/sec1.1.8/p192 -->

## 1.1.8 · 18 Abs also uses the “minus”

> [!summary] Takeaway
> 18 Abs also uses the “minus” operator - , which, when used with a single operand, as in (- x) , indicates negation.

**Key:** 18 Abs also uses the “minus” operator - , which, when used with a single operand, as in (- x) , indicates negation. The source illustrates 18 abs also uses the “minus”.

<details><summary>Brief (verbatim)</summary>

- 18 Abs also uses the “minus” operator - , which, when used with a single operand, as in (- x) , indicates negation.

</details>

<details><summary>Full source</summary>

18 [[Abs]] also uses the “minus” operator - ,
which, when used with a single operand, as in (- x) , indicates
negation.

</details>

<!-- uri: book://sicp/ch1/sec1.1.8/p193 -->

## 1.1.8 · 19 A minor difference between if

> [!summary] Takeaway
> 19 A minor difference between if and cond is that the ⟨ e ⟩ part of each cond clause may be a sequence of expressions.

**Key:** 19 A minor difference between if and cond is that the ⟨ e ⟩ part of each cond clause may be a sequence of expressions. If the corresponding ⟨ p ⟩ is found to be true, the expressions ⟨ e ⟩ are evaluated in sequence and the value of the final expression in the sequence is returned as the value of the cond .

<details><summary>Brief (verbatim)</summary>

- 19 A minor difference between if and cond is that the ⟨ e ⟩ part of each cond clause may be a sequence of expressions.
- If the corresponding ⟨ p ⟩ is found to be true, the expressions ⟨ e ⟩ are evaluated in sequence and the value of the final expression in the sequence is returned as the value of the cond .

</details>

<details><summary>Full source</summary>

19 A minor difference between if and cond is
that the ⟨ e ⟩ part of each cond clause may be a sequence of
expressions.  If the corresponding ⟨ p ⟩ is found to be true, the
expressions ⟨ e ⟩ [[are]] evaluated in sequence and the value of the final
expression in the sequence is returned as the value of the cond .  In an if expression, however, the ⟨ consequent ⟩ and ⟨ alternative ⟩ must be single expressions.

</details>

<!-- uri: book://sicp/ch1/sec1.1.8/p194 -->

## 1.1.8 · 20 Declarative and imperative descriptions are

> [!summary] Takeaway
> 20 Declarative and imperative descriptions are intimately related, as indeed are mathematics and computer science.

**Key:** 20 Declarative and imperative descriptions are intimately related, as indeed are mathematics and computer science. For instance, to say that the answer produced by a program is “correct” is to make a declarative statement about the program.

<details><summary>Brief (verbatim)</summary>

- 20 Declarative and imperative descriptions are intimately related, as indeed are mathematics and computer science.
- For instance, to say that the answer produced by a program is “correct” is to make a declarative statement about the program.

</details>

<details><summary>Full source</summary>

20 [[Declarative]]
and imperative descriptions [[are]] intimately related, as [[indeed]] [[are]] mathematics
and computer science.  For instance, to say that the answer produced by a
program is “correct” is to make a [[declarative]] statement about the program.
There is a large amount of research aimed at establishing techniques for
proving that programs [[are]] correct, and much of the technical difficulty of this
subject has to do with negotiating the transition between imperative statements
(from which programs [[are]] constructed) and [[declarative]] statements (which can be
used to deduce things).  In a related vein, an important current area in
programming-language [[design]] is the exploration of so-called very [[high-level]]
languages, in which [[one]] actually programs in terms of [[declarative]] statements.
The idea is to make interpreters sophisticated enough so that, given “what
is” knowledge specified by the programmer, they can generate “[[how]] to”
knowledge automatically.  This cannot be done in general, [[but]] there [[are]]
important areas where progress has been made.  We shall revisit this idea in Chapter 4 .

</details>

<!-- uri: book://sicp/ch1/sec1.1.8/p195 -->

## 1.1.8 · 21 This square-root algorithm is actually

> [!summary] Takeaway
> 21 This square-root algorithm is actually a special case of Newton’s method, which is a general technique for finding roots of equations.

**Key:** 21 This square-root algorithm is actually a special case of Newton’s method, which is a general technique for finding roots of equations. The square-root algorithm itself was developed by Heron of Alexandria in the first century A.D.

<details><summary>Brief (verbatim)</summary>

- 21 This square-root algorithm is actually a special case of Newton’s method, which is a general technique for finding roots of equations.
- The square-root algorithm itself was developed by Heron of Alexandria in the first century A.D.

</details>

<details><summary>Full source</summary>

21 This square-root algorithm
is actually a special case of [[Newton]]’s method, which is a general technique for
finding roots of equations.  The square-root algorithm itself was developed by
[[Heron]] of [[Alexandria]] in the first century A.D. We will see [[how]] to
express the general [[Newton]]’s method as a [[Lisp]] procedure in 1.3.4 .

</details>

<!-- uri: book://sicp/ch1/sec1.1.8/p196 -->

## 1.1.8 · 22 We will usually give predicates

> [!summary] Takeaway
> 22 We will usually give predicates names ending with question marks, to help us remember that they are predicates.

**Key:** 22 We will usually give predicates names ending with question marks, to help us remember that they are predicates. This is just a stylistic convention.

<details><summary>Brief (verbatim)</summary>

- 22 We will usually give predicates names ending with question marks, to help us remember that they are predicates.
- This is just a stylistic convention.

</details>

<details><summary>Full source</summary>

22 We will usually give predicates
names ending with question marks, to help us remember that they [[are]] predicates.
This is just a stylistic convention.  As far as the interpreter is concerned,
the question mark is just an ordinary character.

</details>

<!-- uri: book://sicp/ch1/sec1.1.8/p197 -->

## 1.1.8 · 23 Observe that we express our

> [!summary] Takeaway
> 23 Observe that we express our initial guess as 1.0 rather than 1.

**Key:** 23 Observe that we express our initial guess as 1.0 rather than 1. This would not make any difference in many Lisp implementations.

<details><summary>Brief (verbatim)</summary>

- 23 Observe that we express our initial guess as 1.0 rather than 1.
- This would not make any difference in many Lisp implementations.

</details>

<details><summary>Full source</summary>

23 Observe that we express our
initial guess as 1.0 rather than 1.  This would not make [[any]] difference in many
[[Lisp]] implementations. [[MIT [[Scheme]]]], however, distinguishes between
exact integers and decimal values, and dividing two integers produces a
rational number rather than a decimal.  For example, dividing 10 by 6 yields
5/3, while dividing 10.0 by 6.0 yields 1.6666666666666667.  (We will learn [[how]]
to implement arithmetic on rational numbers in 2.1.1 .)  If we
start with an initial guess of 1 in our square-root program, and x is an
exact integer, all subsequent values produced in the square-root computation
will be rational numbers rather than decimals.  Mixed operations on rational
numbers and decimals always yield decimals, so starting with an initial guess
of 1.0 forces all subsequent values to be decimals.

</details>

<!-- uri: book://sicp/ch1/sec1.1.8/p198 -->

## 1.1.8 · 24 Readers who are worried about

> [!summary] Takeaway
> 24 Readers who are worried about the efficiency issues involved in using procedure calls to implement iteration should note the remarks on “tail recursion” in 1.2.1 .

**Key:** 24 Readers who are worried about the efficiency issues involved in using procedure calls to implement iteration should note the remarks on “tail recursion” in 1.2.1 . The source illustrates 24 readers who are worried about.

<details><summary>Brief (verbatim)</summary>

- 24 Readers who are worried about the efficiency issues involved in using procedure calls to implement iteration should note the remarks on “tail recursion” in 1.2.1 .

</details>

<details><summary>Full source</summary>

24 Readers
who [[are]] worried about the efficiency issues involved in using procedure calls
to implement iteration should note the remarks on “tail recursion” in 1.2.1 .

</details>

<!-- uri: book://sicp/ch1/sec1.1.8/p199 -->

## 1.1.8 · 25 It is not even clear

> [!summary] Takeaway
> 25 It is not even clear which of these procedures is a more efficient implementation.

**Key:** 25 It is not even clear which of these procedures is a more efficient implementation. This depends upon the hardware available.

<details><summary>Brief (verbatim)</summary>

- 25 It is not even clear which of these procedures is a more efficient implementation.
- This depends upon the hardware available.

</details>

<details><summary>Full source</summary>

25 It is not [[even]]
clear which of these [[procedures]] is a more efficient implementation.  This
depends upon the hardware available.  There [[are]] machines for which the
“obvious” implementation is the less efficient [[one]].  Consider a machine that
has extensive tables of logarithms and antilogarithms stored in a very
efficient manner.

</details>

<!-- uri: book://sicp/ch1/sec1.1.8/p200 -->

## 1.1.8 · 26 The concept of consistent renaming

> [!summary] Takeaway
> 26 The concept of consistent renaming is actually subtle and difficult to define formally.

**Key:** 26 The concept of consistent renaming is actually subtle and difficult to define formally. Famous logicians have made embarrassing errors here.

<details><summary>Brief (verbatim)</summary>

- 26 The concept of consistent renaming is actually subtle and difficult to define formally.
- Famous logicians have made embarrassing errors here.

</details>

<details><summary>Full source</summary>

26 The concept of consistent renaming is actually subtle
and difficult to define formally.  Famous logicians have made embarrassing
errors [[here]].

</details>

<!-- uri: book://sicp/ch1/sec1.1.8/p201 -->

## 1.1.8 · 27 Lexical scoping dictates that free

> [!summary] Takeaway
> 27 Lexical scoping dictates that free variables in a procedure are taken to refer to bindings made by enclosing procedure definitions; that is, they are looked up in the environment in which the procedure was defined.

**Key:** 27 Lexical scoping dictates that free variables in a procedure are taken to refer to bindings made by enclosing procedure definitions; that is, they are looked up in the environment in which the procedure was defined. We will see how this works in detail in chapter 3 when we study environments and the detailed behavior of the interpreter.

<details><summary>Brief (verbatim)</summary>

- 27 Lexical scoping dictates that free variables in a procedure are taken to refer to bindings made by enclosing procedure definitions; that is, they are looked up in the environment in which the procedure was defined.
- We will see how this works in detail in chapter 3 when we study environments and the detailed behavior of the interpreter.

</details>

<details><summary>Full source</summary>

27 Lexical scoping dictates 
that free variables in a procedure [[are]] taken to refer to bindings made by enclosing 
procedure definitions; that is, they [[are]] looked up in the environment in which the
procedure was defined. We will see [[how]] this works in detail in chapter 3 when we study 
environments and the detailed behavior of the interpreter.

</details>

<!-- uri: book://sicp/ch1/sec1.1.8/p202 -->

## 1.1.8 · 28 Embedded definitions must come first

> [!summary] Takeaway
> 28 Embedded definitions must come first in a procedure body.

**Key:** 28 Embedded definitions must come first in a procedure body. The management is not responsible for the consequences of running programs that intertwine definition and use.

<details><summary>Brief (verbatim)</summary>

- 28 Embedded definitions must come first in a procedure body.
- The management is not responsible for the consequences of running programs that intertwine definition and use.

</details>

<details><summary>Full source</summary>

28 Embedded definitions must come
first in a procedure body. The management is not responsible for the
consequences of [[running]] programs that intertwine definition and [[use]].

</details>
