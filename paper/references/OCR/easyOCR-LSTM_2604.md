L O N G S H O R T - T E R M M E M O R Y
N e u r a l C o m p u t a t io n 9 ( 8 ) :1 7 3 5 { 1 7 8 0 , 1 9 9 7
J (cid:127)u r g e n S c h m i d h u b e r S e p p H o c h r e i t e r
I D S I A F a k u l t (cid:127)a t f (cid:127)u r I n f o r m a t i k
C o r s o E l v e z i a 3 6 T e c h n i s c h e U n i v e r s i t (cid:127)a t M (cid:127)u n c h e n
6 9 0 0 L u g a n o , S w i t z e r l a n d 8 0 2 9 0 M (cid:127)u n c h e n , G e r m a n y
j u e r g e n @ i d s i a . c h h o c h r e i t @ i n f o r m a t i k . t u - m u e n c h e n . d e
h t t p :/ / w w w .id s ia .c h / ~ ju e r g e n h t t p :/ / w w w 7 .in fo r m a t ik .t u - m u e n c h e n .d e / ~ h o c h r e it
A b s t r a c t
L e a r n in g t o s t o r e in fo r m a t io n o v e r e x t e n d e d t im e in t e r v a ls v ia r e c u r r e n t b a c k p r o p a g a t io n
t a k e s a v e r y lo n g t im e , m o s t ly d u e t o in s u (cid:14) c ie n t , d e c a y in g e r r o r b a c k (cid:13) o w . W e b r ie (cid:13) y r e v ie w
H o c h r e it e r 's 1 9 9 1 a n a ly s is o f t h is p r o b le m , t h e n a d d r e s s it b y in t r o d u c in g a n o v e l, e (cid:14) c ie n t ,
g r a d ie n t - b a s e d m e t h o d c a lle d \ L o n g S h o r t - T e r m M e m o r y " ( L S T M ) . T r u n c a t in g t h e g r a d ie n t
w h e r e t h is d o e s n o t d o h a r m , L S T M c a n le a r n t o b r id g e m in im a l t im e la g s in e x c e s s o f 1 0 0 0
d is c r e t e t im e s t e p s b y e n fo r c in g c o n s ta n t e r r o r (cid:13) o w t h r o u g h \ c o n s t a n t e r r o r c a r r o u s e ls " w it h in
s p e c ia l u n it s . M u lt ip lic a t iv e g a t e u n it s le a r n t o o p e n a n d c lo s e a c c e s s t o t h e c o n s t a n t e r r o r
(cid:13) o w . L S T M is lo c a l in s p a c e a n d t im e ; it s c o m p u t a t io n a l c o m p le x it y p e r t im e s t e p a n d w e ig h t
is O ( 1 ) . O u r e x p e r im e n t s w it h a r t i(cid:12) c ia l d a t a in v o lv e lo c a l, d is t r ib u t e d , r e a l- v a lu e d , a n d n o is y
p a t t e r n r e p r e s e n t a t io n s . I n c o m p a r is o n s w it h R T R L , B P T T , R e c u r r e n t C a s c a d e - C o r r e la t io n ,
E lm a n n e t s , a n d N e u r a l S e q u e n c e C h u n k in g , L S T M le a d s t o m a n y m o r e s u c c e s s fu l r u n s , a n d
le a r n s m u c h fa s t e r . L S T M a ls o s o lv e s c o m p le x , a r t i(cid:12) c ia l lo n g t im e la g t a s k s t h a t h a v e n e v e r
b e e n s o lv e d b y p r e v io u s r e c u r r e n t n e t w o r k a lg o r it h m s .
1 I N T R O D U C T I O N
R e c u r r e n t n e t w o r k s c a n in p r in c ip le u s e t h e ir fe e d b a c k c o n n e c t io n s t o s t o r e r e p r e s e n t a t io n s o f
r e c e n t in p u t e v e n t s in fo r m o f a c t iv a t io n s ( \ s h o r t - t e r m m e m o r y " , a s o p p o s e d t o \ lo n g - t e r m m e m -
o r y " e m b o d ie d b y s lo w ly c h a n g in g w e ig h t s ) . T h is is p o t e n t ia lly s ig n i(cid:12) c a n t fo r m a n y a p p lic a t io n s ,
in c lu d in g s p e e c h p r o c e s s in g , n o n - M a r k o v ia n c o n t r o l, a n d m u s ic c o m p o s it io n ( e .g ., M o z e r 1 9 9 2 ) .
T h e m o s t w id e ly u s e d a lg o r it h m s fo r le a r n in g w h a t t o p u t in s h o r t - t e r m m e m o r y , h o w e v e r , t a k e
t o o m u c h t im e o r d o n o t w o r k w e ll a t a ll, e s p e c ia lly w h e n m in im a l t im e la g s b e t w e e n in p u t s a n d
c o r r e s p o n d in g t e a c h e r s ig n a ls a r e lo n g . A lt h o u g h t h e o r e t ic a lly fa s c in a t in g , e x is t in g m e t h o d s d o
n o t p r o v id e c le a r p r a c t ic a l a d v a n t a g e s o v e r , s a y , b a c k p r o p in fe e d fo r w a r d n e t s w it h lim it e d t im e
w in d o w s . T h is p a p e r w ill r e v ie w a n a n a ly s is o f t h e p r o b le m a n d s u g g e s t a r e m e d y .
T h e p r o b l e m . W it h c o n v e n t io n a l \ B a c k - P r o p a g a t io n T h r o u g h T im e " ( B P T T , e .g ., W illia m s
a n d Z ip s e r 1 9 9 2 , W e r b o s 1 9 8 8 ) o r \ R e a l- T im e R e c u r r e n t L e a r n in g " ( R T R L , e .g ., R o b in s o n a n d
F a lls id e 1 9 8 7 ) , e r r o r s ig n a ls \ (cid:13) o w in g b a c k w a r d s in t im e " t e n d t o e it h e r ( 1 ) b lo w u p o r ( 2 ) v a n is h :
t h e t e m p o r a l e v o lu t io n o f t h e b a c k p r o p a g a t e d e r r o r e x p o n e n t ia lly d e p e n d s o n t h e s iz e o f t h e
w e ig h t s ( H o c h r e it e r 1 9 9 1 ) . C a s e ( 1 ) m a y le a d t o o s c illa t in g w e ig h t s , w h ile in c a s e ( 2 ) le a r n in g t o
b r id g e lo n g t im e la g s t a k e s a p r o h ib it iv e a m o u n t o f t im e , o r d o e s n o t w o r k a t a ll ( s e e s e c t io n 3 ) .
T h e r e m e d y . T h is p a p e r p r e s e n t s \ L o n g S h o r t - T e r m M e m o r y " ( L S T M ) , a n o v e l r e c u r r e n t
n e t w o r k a r c h it e c t u r e in c o n ju n c t io n w it h a n a p p r o p r ia t e g r a d ie n t - b a s e d le a r n in g a lg o r it h m . L S T M
is d e s ig n e d t o o v e r c o m e t h e s e e r r o r b a c k - (cid:13) o w p r o b le m s . I t c a n le a r n t o b r id g e t im e in t e r v a ls in
e x c e s s o f 1 0 0 0 s t e p s e v e n in c a s e o f n o is y , in c o m p r e s s ib le in p u t s e q u e n c e s , w it h o u t lo s s o f s h o r t
t im e la g c a p a b ilit ie s . T h is is a c h ie v e d b y a n e (cid:14) c ie n t , g r a d ie n t - b a s e d a lg o r it h m fo r a n a r c h it e c t u r e
1

e n fo r c in g c o n s t a n t ( t h u s n e it h e r e x p lo d in g n o r v a n is h in g ) e r r o r (cid:13) o w t h r o u g h in t e r n a l s t a t e s o f
s p e c ia l u n it s ( p r o v id e d t h e g r a d ie n t c o m p u t a t io n is t r u n c a t e d a t c e r t a in a r c h it e c t u r e - s p e c i(cid:12) c p o in t s
| t h is d o e s n o t a (cid:11) e c t lo n g - t e r m e r r o r (cid:13) o w t h o u g h ) .
O u t l i n e o f p a p e r . S e c t io n 2 w ill b r ie (cid:13) y r e v ie w p r e v io u s w o r k . S e c t io n 3 b e g in s w it h a n o u t lin e
o f t h e d e t a ile d a n a ly s is o f v a n is h in g e r r o r s d u e t o H o c h r e it e r ( 1 9 9 1 ) . I t w ill t h e n in t r o d u c e a n a iv e
a p p r o a c h t o c o n s t a n t e r r o r b a c k p r o p fo r d id a c t ic p u r p o s e s , a n d h ig h lig h t it s p r o b le m s c o n c e r n in g
in fo r m a t io n s t o r a g e a n d r e t r ie v a l. T h e s e p r o b le m s w ill le a d t o t h e L S T M a r c h it e c t u r e a s d e s c r ib e d
in S e c t io n 4 . S e c t io n 5 w ill p r e s e n t n u m e r o u s e x p e r im e n t s a n d c o m p a r is o n s w it h c o m p e t in g
m e t h o d s . L S T M o u t p e r fo r m s t h e m , a n d a ls o le a r n s t o s o lv e c o m p le x , a r t i(cid:12) c ia l t a s k s n o o t h e r
r e c u r r e n t n e t a lg o r it h m h a s s o lv e d . S e c t io n 6 w ill d is c u s s L S T M 's lim it a t io n s a n d a d v a n t a g e s . T h e
a p p e n d ix c o n t a in s a d e t a ile d d e s c r ip t io n o f t h e a lg o r it h m ( A .1 ) , a n d e x p lic it e r r o r (cid:13) o w fo r m u la e
( A .2 ) .
2 P R E V I O U S W O R K
T h is s e c t io n w ill fo c u s o n r e c u r r e n t n e t s w it h t im e - v a r y in g in p u t s ( a s o p p o s e d t o n e t s w it h s t a -
t io n a r y in p u t s a n d (cid:12) x p o in t - b a s e d g r a d ie n t c a lc u la t io n s , e .g ., A lm e id a 1 9 8 7 , P in e d a 1 9 8 7 ) .
G r a d i e n t - d e s c e n t v a r i a n t s . T h e a p p r o a c h e s o f E lm a n ( 1 9 8 8 ) , F a h lm a n ( 1 9 9 1 ) , W illia m s
( 1 9 8 9 ) , S c h m id h u b e r ( 1 9 9 2 a ) , P e a r lm u t t e r ( 1 9 8 9 ) , a n d m a n y o f t h e r e la t e d a lg o r it h m s in P e a r l-
m u t t e r 's c o m p r e h e n s iv e o v e r v ie w ( 1 9 9 5 ) s u (cid:11) e r fr o m t h e s a m e p r o b le m s a s B P T T a n d R T R L ( s e e
S e c t io n s 1 a n d 3 ) .
T i m e - d e l a y s . O t h e r m e t h o d s t h a t s e e m p r a c t ic a l fo r s h o r t t im e la g s o n ly a r e T im e - D e la y
N e u r a l N e t w o r k s ( L a n g e t a l. 1 9 9 0 ) a n d P la t e 's m e t h o d ( P la t e 1 9 9 3 ) , w h ic h u p d a t e s u n it a c t iv a -
t io n s b a s e d o n a w e ig h t e d s u m o f o ld a c t iv a t io n s ( s e e a ls o d e V r ie s a n d P r in c ip e 1 9 9 1 ) . L in e t a l.
( 1 9 9 5 ) p r o p o s e v a r ia n t s o f t im e - d e la y n e t w o r k s c a lle d N A R X n e t w o r k s .
T i m e c o n s t a n t s . T o d e a l w it h lo n g t im e la g s , M o z e r ( 1 9 9 2 ) u s e s t im e c o n s t a n t s in (cid:13) u e n c in g
c h a n g e s o f u n it a c t iv a t io n s ( d e V r ie s a n d P r in c ip e 's a b o v e - m e n t io n e d a p p r o a c h ( 1 9 9 1 ) m a y in fa c t
b e v ie w e d a s a m ix t u r e o f T D N N a n d t im e c o n s t a n t s ) . F o r lo n g t im e la g s , h o w e v e r , t h e t im e
c o n s t a n t s n e e d e x t e r n a l (cid:12) n e t u n in g ( M o z e r 1 9 9 2 ) . S u n e t a l.'s a lt e r n a t iv e a p p r o a c h ( 1 9 9 3 ) u p d a t e s
t h e a c t iv a t io n o f a r e c u r r e n t u n it b y a d d in g t h e o ld a c t iv a t io n a n d t h e ( s c a le d ) c u r r e n t n e t in p u t .
T h e n e t in p u t , h o w e v e r , t e n d s t o p e r t u r b t h e s t o r e d in fo r m a t io n , w h ic h m a k e s lo n g - t e r m s t o r a g e
im p r a c t ic a l.
R i n g ' s a p p r o a c h . R in g ( 1 9 9 3 ) a ls o p r o p o s e d a m e t h o d fo r b r id g in g lo n g t im e la g s . W h e n e v e r
a u n it in h is n e t w o r k r e c e iv e s c o n (cid:13) ic t in g e r r o r s ig n a ls , h e a d d s a h ig h e r o r d e r u n it in (cid:13) u e n c in g
a p p r o p r ia t e c o n n e c t io n s . A lt h o u g h h is a p p r o a c h c a n s o m e t im e s b e e x t r e m e ly fa s t , t o b r id g e a
t im e la g in v o lv in g 1 0 0 s t e p s m a y r e q u ir e t h e a d d it io n o f 1 0 0 u n it s . A ls o , R in g 's n e t d o e s n o t
g e n e r a liz e t o u n s e e n la g d u r a t io n s .
B e n g i o e t a l . ' s a p p r o a c h e s . B e n g io e t a l. ( 1 9 9 4 ) in v e s t ig a t e m e t h o d s s u c h a s s im u la t e d
a n n e a lin g , m u lt i- g r id r a n d o m s e a r c h , t im e - w e ig h t e d p s e u d o - N e w t o n o p t im iz a t io n , a n d d is c r e t e
e r r o r p r o p a g a t io n . T h e ir \ la t c h " a n d \ 2 - s e q u e n c e " p r o b le m s a r e v e r y s im ila r t o p r o b le m 3 a w it h
m in im a l t im e la g 1 0 0 ( s e e E x p e r im e n t 3 ) . B e n g io a n d F r a s c o n i ( 1 9 9 4 ) a ls o p r o p o s e a n E M a p p r o a c h
fo r p r o p a g a t in g t a r g e t s . W it h n s o - c a lle d \ s t a t e n e t w o r k s " , a t a g iv e n t im e , t h e ir s y s t e m c a n b e
in o n e o f o n ly n d i(cid:11) e r e n t s t a t e s . S e e a ls o b e g in n in g o f S e c t io n 5 . B u t t o s o lv e c o n t in u o u s p r o b le m s
s u c h a s t h e \ a d d in g p r o b le m " ( S e c t io n 5 .4 ) , t h e ir s y s t e m w o u ld r e q u ir e a n u n a c c e p t a b le n u m b e r
o f s t a t e s ( i.e ., s t a t e n e t w o r k s ) .
K a l m a n (cid:12) l t e r s . P u s k o r iu s a n d F e ld k a m p ( 1 9 9 4 ) u s e K a lm a n (cid:12) lt e r t e c h n iq u e s t o im p r o v e
r e c u r r e n t n e t p e r fo r m a n c e . S in c e t h e y u s e \ a d e r iv a t iv e d is c o u n t fa c t o r im p o s e d t o d e c a y e x p o -
n e n t ia lly t h e e (cid:11) e c t s o f p a s t d y n a m ic d e r iv a t iv e s ," t h e r e is n o r e a s o n t o b e lie v e t h a t t h e ir K a lm a n
F ilt e r T r a in e d R e c u r r e n t N e t w o r k s w ill b e u s e fu l fo r v e r y lo n g m in im a l t im e la g s .
S e c o n d o r d e r n e t s . W e w ill s e e t h a t L S T M u s e s m u lt ip lic a t iv e u n it s ( M U s ) t o p r o t e c t e r r o r
(cid:13) o w fr o m u n w a n t e d p e r t u r b a t io n s . I t is n o t t h e (cid:12) r s t r e c u r r e n t n e t m e t h o d u s in g M U s t h o u g h .
F o r in s t a n c e , W a t r o u s a n d K u h n ( 1 9 9 2 ) u s e M U s in s e c o n d o r d e r n e t s . S o m e d i(cid:11) e r e n c e s t o L S T M
a r e : ( 1 ) W a t r o u s a n d K u h n 's a r c h it e c t u r e d o e s n o t e n fo r c e c o n s t a n t e r r o r (cid:13) o w a n d is n o t d e s ig n e d
2

t o s o lv e lo n g t im e la g p r o b le m s . ( 2 ) I t h a s fu lly c o n n e c t e d s e c o n d - o r d e r s ig m a - p i u n it s , w h ile t h e
L S T M a r c h it e c t u r e 's M U s a r e u s e d o n ly t o g a t e a c c e s s t o c o n s t a n t e r r o r (cid:13) o w . ( 3 ) W a t r o u s a n d
2
K u h n 's a lg o r it h m c o s t s O ( W ) o p e r a t io n s p e r t im e s t e p , o u r s o n ly O ( W ) , w h e r e W is t h e n u m b e r
| o f w e ig h | t s . S e | e a ls o | M ille r | a n d G | ile s ( 1 | 9 9 3 ) | fo r a d | d it io n a | l w o r k o n | M U s . |     |     |
| ------------ | --------- | -------- | -------- | ------- | --------- | ------- | -------- | ----------- | ------------- | ------- | --- | --- |
S i m p l e w e i g h t g u e s s i n g . T o a v o id lo n g t im e la g p r o b le m s o f g r a d ie n t - b a s e d a p p r o a c h e s w e
m a y s im p ly r a n d o m ly in it ia liz e a ll n e t w o r k w e ig h t s u n t il t h e r e s u lt in g n e t h a p p e n s t o c la s s ify a ll
t r a in in g s e q u e n c e s c o r r e c t ly . I n fa c t , r e c e n t ly w e d is c o v e r e d ( S c h m id h u b e r a n d H o c h r e it e r 1 9 9 6 ,
H o c h r e it e r a n d S c h m id h u b e r 1 9 9 6 , 1 9 9 7 ) t h a t s im p le w e ig h t g u e s s in g s o lv e s m a n y o f t h e p r o b le m s
in ( B e n g io 1 9 9 4 , B e n g io a n d F r a s c o n i 1 9 9 4 , M ille r a n d G ile s 1 9 9 3 , L in e t a l. 1 9 9 5 ) fa s t e r t h a n
t h e a lg o r it h m s p r o p o s e d t h e r e in . T h is d o e s n o t m e a n t h a t w e ig h t g u e s s in g is a g o o d a lg o r it h m .
I t ju s t m e a n s t h a t t h e p r o b le m s a r e v e r y s im p le . M o r e r e a lis t ic t a s k s r e q u ir e e it h e r m a n y fr e e
p a r a m e t e r s ( e .g ., in p u t w e ig h t s ) o r h ig h w e ig h t p r e c is io n ( e .g ., fo r c o n t in u o u s - v a lu e d p a r a m e t e r s ) ,
| s u c h t h | a t g u e | s s in g b | e c o m e | s c o m | p le t e ly | in fe a | s ib le . |     |     |     |     |     |
| ----------- | --------- | ---------- | --------- | ------- | ----------- | ------- | --------- | --- | --- | --- | --- | --- |
A d a p t i v e s e q u e n c e c h u n k e r s . S c h m id h u b e r 's h ie r a r c h ic a l c h u n k e r s y s t e m s ( 1 9 9 2 b , 1 9 9 3 )
d o h a v e a c a p a b ilit y t o b r id g e a r b it r a r y t im e la g s , b u t o n ly if t h e r e is lo c a l p r e d ic t a b ilit y a c r o s s t h e
s u b s e q u e n c e s c a u s in g t h e t im e la g s ( s e e a ls o M o z e r 1 9 9 2 ) . F o r in s t a n c e , in h is p o s t d o c t o r a l t h e s is
( 1 9 9 3 ) , S c h m id h u b e r u s e s h ie r a r c h ic a l r e c u r r e n t n e t s t o r a p id ly s o lv e c e r t a in g r a m m a r le a r n in g
t a s k s in v o lv in g m in im a l t im e la g s in e x c e s s o f 1 0 0 0 s t e p s . T h e p e r fo r m a n c e o f c h u n k e r s y s t e m s ,
h o w e v e r , d e t e r io r a t e s a s t h e n o is e le v e l in c r e a s e s a n d t h e in p u t s e q u e n c e s b e c o m e le s s c o m p r e s s ib le .
| L S T M | d o e s n | o t s u (cid:11) | e r fr o m | t h is | p r o b le | m . |         |       |       |     |     |     |
| ------- | --------- | ---------------- | ---------- | ------ | ---------- | --- | ------- | ----- | ----- | --- | --- | --- |
| 3 C     | O N       | S T A            | N T        | E R    | R O        | R B | A C     | K P R | O P   |     |     |     |
| 3 . 1 E | X P O     | N E              | N T I A    | L L Y  | D E        | C A | Y I N G | E R   | R O R |     |     |     |
C o n v e n t i o n a l B P T T ( e .g . W illia m s a n d Z ip s e r 1 9 9 2 ) . O u t p u t u n it k 's t a r g e t a t t im e t is
| d e n o t e d | b y d k | ( t ) . U | s in g m | e a n s q | u a r e d | e r r o r | , k 's e      | r r o r s ig | n a l is            |     |     |     |
| ------------- | ------- | --------- | -------- | --------- | --------- | --------- | ------------- | ------------ | ------------------- | --- | --- | --- |
|               |         |           |          |           |           | 0         |               |              | k                   |     |     |     |
|               |         |           |          | #         | k ( t ) = | f ( n     | e t k ( t ) ) | ( d k ( t )  | (cid:0) y ( t ) ) ; |     |     |     |
k
w h e r e
i
|     |     |     |     |     |     | y ( t ) | = f i ( n | e t i ( t ) ) |     |     |     |     |
| --- | --- | --- | --- | --- | --- | ------- | --------- | ------------- | --- | --- | --- | --- |
is t h e a c t iv a t io n o f a n o n - in p u t u n it i w it h d i(cid:11) e r e n t ia b le a c t iv a t io n fu n c t io n f ,
i
X
j
|     |     |     |     |     | n e | t i ( t ) = | w   | ij y ( t | (cid:0) 1 ) |     |     |     |
| --- | --- | --- | --- | --- | --- | ----------- | --- | -------- | ----------- | --- | --- | --- |
j
is u n it i 's c u r r e n t n e t in p u t , a n d w is t h e w e ig h t o n t h e c o n n e c t io n fr o m u n it j t o i . S o m e
ij
| n o n - o u t | p u t u n | it j 's | b a c k p r | o p a g a | t e d e r | r o r s ig | n a l is |     |     |     |     |     |
| ------------- | --------- | ------- | ----------- | --------- | --------- | ---------- | -------- | --- | --- | --- | --- | --- |
X
0
|     |     |     |     | #   | j ( t ) = | f j ( n e | t j ( t ) ) | w ij | # i ( t + 1 ) : |     |     |     |
| --- | --- | --- | --- | --- | --------- | --------- | ----------- | ---- | --------------- | --- | --- | --- |
i
l
T h e c o r r e s p o n d in g c o n t r ib u t io n t o w j l 's t o t a l w e ig h t u p d a t e is (cid:11) # j ( t ) y ( t (cid:0) 1 ) , w h e r e (cid:11) is t h e
| le a r n in g | r a t e , | a n d l | s t a n d s | fo r a n | a r b it | r a r y u | n it c o | n n e c t e | d t o u n it j | .   |     |     |
| ------------- | --------- | ------- | ----------- | -------- | -------- | --------- | -------- | ----------- | -------------- | --- | --- | --- |
O u t l i n e o f H o c h r e i t e r ' s a n a l y s i s ( 1 9 9 1 , p a g e 1 9 - 2 1 ) . S u p p o s e w e h a v e a fu lly c o n n e c t e d
n e t w h o s e n o n - in p u t u n it in d ic e s r a n g e fr o m 1 t o n . L e t u s fo c u s o n lo c a l e r r o r (cid:13) o w fr o m u n it u
t o u n it v ( la t e r w e w ill s e e t h a t t h e a n a ly s is im m e d ia t e ly e x t e n d s t o g lo b a l e r r o r (cid:13) o w ) . T h e e r r o r
o c c u r r in g a t a n a r b it r a r y u n it u a t t im e s t e p t is p r o p a g a t e d \ b a c k in t o t im e " fo r q t im e s t e p s , t o
| a n a r b it | r a r y u | n it v . | T h is w | ill s c a | le t h e | e r r o r | b y t h | e fo llo w | in g fa c t o r | :   |     |     |
| ------------ | --------- | -------- | -------- | --------- | -------- | --------- | ------- | ---------- | --------------- | --- | --- | --- |
(
0
|     |     | @ # | v ( t (cid:0) | q ) |         | f v       | ( n e t v     | ( t (cid:0) 1 ) ) | w u v                  | q =    | 1   |       |
| --- | --- | --- | ------------- | --- | ------- | --------- | ------------- | ----------------- | ---------------------- | ------ | --- | ----- |
|     |     |     |               | =   |         |           | P             |                   |                        |        | :   | ( 1 ) |
|     |     |     |               |     | 0       |           |               | n @               | # l ( t(cid:0) q + 1 ) |        |     |       |
|     |     |     | @ # u ( t )   |     | f v ( n | e t v ( t | (cid:0) q ) ) | l= 1              | @ # u ( t) w           | lv q > | 1   |       |
3

| W it | h l q = v | a n d l | 0 = u ,         | w e o b t | a in : |     |      |                 |                 |                   |       |
| ---- | --------- | ------- | --------------- | --------- | ------ | --- | ---- | --------------- | --------------- | ----------------- | ----- |
|      |           |         |                 |           | n      | n   | q    |                 |                 |                   |       |
|      |           |         |                 |           | X      | X   | Y    |                 |                 |                   |       |
|      |           | @       | # v ( t (cid:0) | q )       |        |     | 0    |                 |                 |                   |       |
|      |           |         |                 | =         | : : :  |     | f lm | ( n e t l m ( t | (cid:0) m ) ) w | l m l m (cid:0) 1 | ( 2 ) |
@ # ( t )
|     |     |     | u   | l   | = 1 | l =         | 1 m = 1 |     |     |     |     |
| --- | --- | --- | --- | --- | --- | ----------- | ------- | --- | --- | --- | --- |
|     |     |     |     |     | 1   | q (cid:0) 1 |         |     |     |     |     |
Q
|     |     |     |     |     | q   | (cid:0) 1 | q   | 0   |     |     |     |
| --- | --- | --- | --- | --- | --- | --------- | --- | --- | --- | --- | --- |
( p r o o f b y in d u c t io n ) . T h e s u m o f t h e n t e r m s m = 1 f l m ( n e t l m ( t (cid:0) m ) ) w l m l m (cid:0) 1 d e t e r m in e s t h e
t o t a l e r r o r b a c k (cid:13) o w ( n o t e t h a t s in c e t h e s u m m a t io n t e r m s m a y h a v e d i(cid:11) e r e n t s ig n s , in c r e a s in g
| t h e n u m   | b e r o f | u n it s n  | d o e s | n o t n e | c e s s a r | ily in c | r e a s e e r | r o r (cid:13) o w ) | .   |     |     |
| ------------- | --------- | ----------- | ------- | --------- | ----------- | -------- | ------------- | -------------------- | --- | --- | --- |
| I n t u i t i | v e e x p | l a n a t i | o n o f | e q u a t | i o n ( 2   | ) . I f  |               |                      |     |     |     |
0
|     |     |     |     | jf  | ( n e t | ( t (cid:0) | m ) ) w | j >           | 1 :0 |     |     |
| --- | --- | --- | --- | --- | ------- | ----------- | ------- | ------------- | ---- | --- | --- |
|     |     |     |     | lm  |         | l m         | l m     | l m (cid:0) 1 |      |     |     |
fo r a ll m ( a s c a n h a p p e n , e .g ., w it h lin e a r f lm ) t h e n t h e la r g e s t p r o d u c t in c r e a s e s e x p o n e n t ia lly
w it h q . T h a t is , t h e e r r o r b lo w s u p , a n d c o n (cid:13) ic t in g e r r o r s ig n a ls a r r iv in g a t u n it v c a n le a d t o
o s c illa t in g w e ig h t s a n d u n s t a b le le a r n in g ( fo r e r r o r b lo w - u p s o r b ifu r c a t io n s s e e a ls o P in e d a 1 9 8 8 ,
| B a ld i a | n d P in e | d a 1 9 9 | 1 , D o y | a 1 9 9 2 | ) . O n | t h e o | t h e r h a n | d , if |     |     |     |
| ---------- | ---------- | --------- | --------- | --------- | ------- | ------- | ------------- | ------ | --- | --- | --- |
0
|     |     |     |     | jf  | ( n e t | ( t (cid:0) | m ) ) w | j <           | 1 :0 |     |     |
| --- | --- | --- | --- | --- | ------- | ----------- | ------- | ------------- | ---- | --- | --- |
|     |     |     |     | lm  |         | l m         | l m     | l m (cid:0) 1 |      |     |     |
fo r a ll m , t h e n t h e la r g e s t p r o d u c t d e c r e a s e s e x p o n e n t ia lly w it h q . T h a t is , t h e e r r o r v a n is h e s , a n d
| n o t h in g | c a n b e | le a r n e | d in a | c c e p t a | b le t im | e . |     |     |     |     |     |
| ------------ | --------- | ---------- | ------ | ----------- | --------- | --- | --- | --- | --- | --- | --- |
I f f is t h e lo g is t ic s ig m o id fu n c t io n , t h e n t h e m a x im a l v a lu e o f f 0 is 0 .2 5 . I f y lm (cid:0) 1 is c o n s t a n t
| lm  |     |     |     |     |     |     |     |     | lm  |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
0
a n d n o t e q u a l t o z e r o , t h e n jf lm ( n e t l m ) w l m l m (cid:0) 1 j t a k e s o n m a x im a l v a lu e s w h e r e
|     |     |     |     |     |                   |     | 1         | 1       |     |     |     |
| --- | --- | --- | --- | --- | ----------------- | --- | --------- | ------- | --- | --- | --- |
|     |     |     |     | w   |                   | =   | c o t h   | ( n e t | ) ; |     |     |
|     |     |     |     |     | l m l m (cid:0) 1 | lm  | (cid:0) 1 | l m     |     |     |     |
|     |     |     |     |     |                   | y   |           | 2       |     |     |     |
g o e s t o z e r o fo r jw l m l m (cid:0) 1 j ! 1 , a n d is le s s t h a n 1 :0 fo r jw l m l m (cid:0) 1 j < 4 :0 ( e .g ., if t h e a b s o lu t e m a x -
im a l w e ig h t v a lu e w m a x is s m a lle r t h a n 4 .0 ) . H e n c e w it h c o n v e n t io n a l lo g is t ic s ig m o id a c t iv a t io n
fu n c t io n s , t h e e r r o r (cid:13) o w t e n d s t o v a n is h a s lo n g a s t h e w e ig h t s h a v e a b s o lu t e v a lu e s b e lo w 4 .0 ,
e s p e c ia lly in t h e b e g in n in g o f t h e t r a in in g p h a s e . I n g e n e r a l t h e u s e o f la r g e r in it ia l w e ig h t s w ill
n o t h e lp t h o u g h | a s s e e n a b o v e , fo r jw j ! 1 t h e r e le v a n t d e r iv a t iv e g o e s t o z e r o \ fa s t e r "
|     |     |     |     |     |     | l m l m (cid:0) 1 |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | ----------------- | --- | --- | --- | --- | --- |
t h a n t h e a b s o lu t e w e ig h t c a n g r o w ( a ls o , s o m e w e ig h t s w ill h a v e t o c h a n g e t h e ir s ig n s b y c r o s s in g
z e r o ) . L ik e w is e , in c r e a s in g t h e le a r n in g r a t e d o e s n o t h e lp e it h e r | it w ill n o t c h a n g e t h e r a t io o f
lo n g - r a n g e e r r o r (cid:13) o w a n d s h o r t - r a n g e e r r o r (cid:13) o w . B P T T is t o o s e n s it iv e t o r e c e n t d is t r a c t io n s . ( A
| v e r y s im | ila r , m | o r e r e c | e n t a n | a ly s is | w a s p | r e s e n t | e d b y B e | n g io e t | a l. 1 9 9 4 ) | .   |     |
| ------------ | --------- | ----------- | --------- | --------- | ------- | ----------- | ----------- | ---------- | -------------- | --- | --- |
G l o b a l e r r o r (cid:13) o w . T h e lo c a l e r r o r (cid:13) o w a n a ly s is a b o v e im m e d ia t e ly s h o w s t h a t g lo b a l e r r o r
| (cid:13) o w v a n | is h e s , t | o o . T o | s e e t h | is , c o m | p u t e |     |     |     |     |     |     |
| ------------------ | ------------ | --------- | --------- | ---------- | ------- | --- | --- | --- | --- | --- | --- |
X
|     |     |     |     |     |     |     | @ # v | ( t (cid:0) q ) |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | ----- | --------------- | --- | --- | --- |
:
|     |     |     |     |     |       |             | @ #    | u ( t ) |     |     |     |
| --- | --- | --- | --- | --- | ----- | ----------- | ------ | ------- | --- | --- | --- |
|     |     |     |     |     | u : u | o u t p u t | u n it |         |     |     |     |
W e a k u p p e r b o u n d f o r s c a l i n g f a c t o r . T h e fo llo w in g , s lig h t ly e x t e n d e d v a n is h in g e r r o r
a n a ly s is a ls o t a k e s n , t h e n u m b e r o f u n it s , in t o a c c o u n t . F o r q > 1 , fo r m u la ( 2 ) c a n b e r e w r it t e n
a s
q Y (cid:0) 1
|     |     |     | T   | 0             |     |     | 0               |       | 0           |                   |     |
| --- | --- | --- | --- | ------------- | --- | --- | --------------- | ----- | ----------- | ----------------- | --- |
|     |     | ( W | T ) | F ( t (cid:0) | 1 ) | ( W | F ( t (cid:0) m | ) ) W | f ( n e t ( | t (cid:0) q ) ) ; |     |
|     |     |     | u   |               |     |     |                 | v     | v v         |                   |     |
m = 2
w h e r e t h e w e ig h t m a t r ix W is d e (cid:12) n e d b y [W ] ij := w ij , v 's o u t g o in g w e ig h t v e c t o r W v is d e (cid:12) n e d b y
[W v ] i := [W ] iv = w iv , u 's in c o m in g w e ig h t v e c t o r W u T is d e (cid:12) n e d b y [W u T ] i := [W ] u i = w u i , a n d fo r
m = 1 ; : : : ; q , F 0 ( t (cid:0) m ) is t h e d ia g o n a l m a t r ix o f (cid:12) r s t o r d e r d e r iv a t iv e s d e (cid:12) n e d a s : [F 0 ( t (cid:0) m ) ] := 0
ij
|     |     | 0   |     | 0   |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
if i 6= j , a n d [F ( t (cid:0) m ) ] ij := f i ( n e t i ( t (cid:0) m ) ) o t h e r w is e . H e r e T is t h e t r a n s p o s it io n o p e r a t o r ,
[A ] ij is t h e e le m e n t in t h e i - t h c o lu m n a n d j - t h r o w o f m a t r ix A , a n d [x ] i is t h e i - t h c o m p o n e n t
| o f v e c t o | r x . |     |     |     |     |     |     |     |     |     |     |
| ------------- | ----- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
4

F
w
T
a
w
N
t
u
k
a
w
t
w
W
3
A
a
e
r
N
a
f
v
U s in g a m a t r ix n o r m k : k c o m p a t ib le w it h v e c t o r n o r m k : k , w e d e (cid:12) n e A x
0 0
f := m a x f k F ( t (cid:0) m ) k g : m = 1 ;:::;q A m a x
T
o r m a x f jx jg (cid:20) k x k w e g e t jx y j (cid:20) n k x k k y k : S in c e i= 1 ;:::;n i x x x
0 0 0
jf ( n e t ( t (cid:0) q ) ) j (cid:20) k F ( t (cid:0) q ) k (cid:20) f ; v A v m a x
e o b t a in t h e fo llo w in g in e q u a lit y :
@ # ( t (cid:0) q ) q v q (cid:0) 2 0 q 0
j j (cid:20) n ( f ) k W k k W T k k W k (cid:20) n ( f k W k ) : v x x A u m a x m a x A
@ # ( t ) u
h is in e q u a lit y r e s u lt s fr o m
k W k = k W e k (cid:20) k W k k e k (cid:20) k W k v x v x A v x A
n d
k W T k = k e W k (cid:20) k W k k e k (cid:20) k W k ; x u x A u x A u
h e r e e is t h e u n it v e c t o r w h o s e c o m p o n e n t s a r e 0 e x c e p t fo r t h e k - t h c o m p o n e n t , w h ic h is 1 . k
0
o t e t h a t t h is is a w e a k , e x t r e m e c a s e u p p e r b o u n d | it w ill b e r e a c h e d o n ly if a ll k F ( t (cid:0) m ) k A
a k e o n m a x im a l v a lu e s , a n d if t h e c o n t r ib u t io n s o f a ll p a t h s a c r o s s w h ic h e r r o r (cid:13) o w s b a c k fr o m
n it u t o u n it v h a v e t h e s a m e s ig n . L a r g e k W k , h o w e v e r , t y p ic a lly r e s u lt in s m a ll v a lu e s o f A
0
F ( t (cid:0) m ) k , a s c o n (cid:12) r m e d b y e x p e r im e n t s ( s e e , e .g ., H o c h r e it e r 1 9 9 1 ) . A
F o r e x a m p le , w it h n o r m s
X
k W k := m a x jw j A r r s
s
n d
k x k := m a x jx j; x r r
0
e h a v e f = 0 :2 5 fo r t h e lo g is t ic s ig m o id . W e o b s e r v e t h a t if m a x
4 :0
jw j (cid:20) w < 8 i ; j ; ij m a x
n
(cid:0) (cid:1)
n w m a x
h e n k W k (cid:20) n w < 4 :0 w ill r e s u lt in e x p o n e n t ia l d e c a y | b y s e t t in g (cid:28) := < 1 :0 , A m a x 4 :0
e o b t a in
@ # ( t (cid:0) q ) v q
j j (cid:20) n ( (cid:28) ) :
@ # ( t ) u
e r e fe r t o H o c h r e it e r 's 1 9 9 1 t h e s is fo r a d d it io n a l r e s u lt s .
. 2 C O N S T A N T E R R O R F L O W : N A I V E A P P R O A C H
s i n g l e u n i t . T o a v o id v a n is h in g e r r o r s ig n a ls , h o w c a n w e a c h ie v e c o n s t a n t e r r o r (cid:13) o w t h r o u g h
s in g le u n it j w it h a s in g le c o n n e c t io n t o it s e lf ? A c c o r d in g t o t h e r u le s a b o v e , a t t im e t , j 's lo c a l
0
r r o r b a c k (cid:13) o w is # ( t ) = f ( n e t ( t ) ) # ( t + 1 ) w . T o e n fo r c e c o n s t a n t e r r o r (cid:13) o w t h r o u g h j , w e j j j j j j
e q u ir e
0
( n e t ( t ) ) w = 1 :0 : f j j j j
o t e t h e s im ila r it y t o M o z e r 's (cid:12) x e d t im e c o n s t a n t s y s t e m ( 1 9 9 2 ) | a t im e c o n s t a n t o f 1 :0 is
1
p p r o p r ia t e fo r p o t e n t ia lly in (cid:12) n it e t im e la g s .
T h e c o n s t a n t e r r o r c a r r o u s e l . I n t e g r a t in g t h e d i(cid:11) e r e n t ia l e q u a t io n a b o v e , w e o b t a in
n e t ( t) j
( n e t ( t ) ) = fo r a r b it r a r y n e t ( t ) . T h is m e a n s : f h a s t o b e lin e a r , a n d u n it j 's a c t i- j j j j w j j
a t io n h a s t o r e m a in c o n s t a n t :
j j
y ( t + 1 ) = f ( n e t ( t + 1 ) ) = f ( w y ( t ) ) = y ( t ) : j j j j j j
1 W e d o n o t u s e t h e e x p r e s s io n \ t im e c o n s t a n t " in t h e d i(cid:11) e r e n t ia l s e n s e , a s , e .g ., P e a r lm u t t e r ( 1 9 9 5 ) .
5

I n t h e e x p e r im e n t s , t h is w ill b e e n s u r e d b y u s in g t h e id e n t it y fu n c t io n f : f ( x ) = x ; 8 x , a n d b y j j
s e t t in g w = 1 :0 . W e r e fe r t o t h is a s t h e c o n s t a n t e r r o r c a r r o u s e l ( C E C ) . C E C w ill b e L S T M 's j j
c e n t r a l fe a t u r e ( s e e S e c t io n 4 ) .
O f c o u r s e u n it j w ill n o t o n ly b e c o n n e c t e d t o it s e lf b u t a ls o t o o t h e r u n it s . T h is in v o k e s t w o
o b v io u s , r e la t e d p r o b le m s ( a ls o in h e r e n t in a ll o t h e r g r a d ie n t - b a s e d a p p r o a c h e s ) :
1 . I n p u t w e i g h t c o n (cid:13) i c t : fo r s im p lic it y , le t u s fo c u s o n a s in g le a d d it io n a l in p u t w e ig h t w . j i
A s s u m e t h a t t h e t o t a l e r r o r c a n b e r e d u c e d b y s w it c h in g o n u n it j in r e s p o n s e t o a c e r t a in in p u t ,
a n d k e e p in g it a c t iv e fo r a lo n g t im e ( u n t il it h e lp s t o c o m p u t e a d e s ir e d o u t p u t ) . P r o v id e d i is n o n -
z e r o , s in c e t h e s a m e in c o m in g w e ig h t h a s t o b e u s e d fo r b o t h s t o r in g c e r t a in in p u t s a n d ig n o r in g
o t h e r s , w w ill o ft e n r e c e iv e c o n (cid:13) ic t in g w e ig h t u p d a t e s ig n a ls d u r in g t h is t im e ( r e c a ll t h a t j is j i
lin e a r ) : t h e s e s ig n a ls w ill a t t e m p t t o m a k e w p a r t ic ip a t e in ( 1 ) s t o r in g t h e in p u t ( b y s w it c h in g j i
o n j ) a n d ( 2 ) p r o t e c t in g t h e in p u t ( b y p r e v e n t in g j fr o m b e in g s w it c h e d o (cid:11) b y ir r e le v a n t la t e r
in p u t s ) . T h is c o n (cid:13) ic t m a k e s le a r n in g d i(cid:14) c u lt , a n d c a lls fo r a m o r e c o n t e x t - s e n s it iv e m e c h a n is m
fo r c o n t r o llin g \ w r it e o p e r a t io n s " t h r o u g h in p u t w e ig h t s .
2 . O u t p u t w e i g h t c o n (cid:13) i c t : a s s u m e j is s w it c h e d o n a n d c u r r e n t ly s t o r e s s o m e p r e v io u s
in p u t . F o r s im p lic it y , le t u s fo c u s o n a s in g le a d d it io n a l o u t g o in g w e ig h t w . T h e s a m e w h a s k j k j
t o b e u s e d fo r b o t h r e t r ie v in g j 's c o n t e n t a t c e r t a in t im e s a n d p r e v e n t in g j fr o m d is t u r b in g k
a t o t h e r t im e s . A s lo n g a s u n it j is n o n - z e r o , w w ill a t t r a c t c o n (cid:13) ic t in g w e ig h t u p d a t e s ig n a ls k j
g e n e r a t e d d u r in g s e q u e n c e p r o c e s s in g : t h e s e s ig n a ls w ill a t t e m p t t o m a k e w p a r t ic ip a t e in ( 1 ) k j
a c c e s s in g t h e in fo r m a t io n s t o r e d in j a n d | a t d i(cid:11) e r e n t t im e s | ( 2 ) p r o t e c t in g u n it k fr o m b e in g
p e r t u r b e d b y j . F o r in s t a n c e , w it h m a n y t a s k s t h e r e a r e c e r t a in \ s h o r t t im e la g e r r o r s " t h a t c a n b e
r e d u c e d in e a r ly t r a in in g s t a g e s . H o w e v e r , a t la t e r t r a in in g s t a g e s j m a y s u d d e n ly s t a r t t o c a u s e
a v o id a b le e r r o r s in s it u a t io n s t h a t a lr e a d y s e e m e d u n d e r c o n t r o l b y a t t e m p t in g t o p a r t ic ip a t e in
r e d u c in g m o r e d i(cid:14) c u lt \ lo n g t im e la g e r r o r s " . A g a in , t h is c o n (cid:13) ic t m a k e s le a r n in g d i(cid:14) c u lt , a n d
c a lls fo r a m o r e c o n t e x t - s e n s it iv e m e c h a n is m fo r c o n t r o llin g \ r e a d o p e r a t io n s " t h r o u g h o u t p u t
w e ig h t s .
O f c o u r s e , in p u t a n d o u t p u t w e ig h t c o n (cid:13) ic t s a r e n o t s p e c i(cid:12) c fo r lo n g t im e la g s , b u t o c c u r fo r
s h o r t t im e la g s a s w e ll. T h e ir e (cid:11) e c t s , h o w e v e r , b e c o m e p a r t ic u la r ly p r o n o u n c e d in t h e lo n g t im e
la g c a s e : a s t h e t im e la g in c r e a s e s , ( 1 ) s t o r e d in fo r m a t io n m u s t b e p r o t e c t e d a g a in s t p e r t u r b a t io n
fo r lo n g e r a n d lo n g e r p e r io d s , a n d | e s p e c ia lly in a d v a n c e d s t a g e s o f le a r n in g | ( 2 ) m o r e a n d
m o r e a lr e a d y c o r r e c t o u t p u t s a ls o r e q u ir e p r o t e c t io n a g a in s t p e r t u r b a t io n .
D u e t o t h e p r o b le m s a b o v e t h e n a iv e a p p r o a c h d o e s n o t w o r k w e ll e x c e p t in c a s e o f c e r t a in
s im p le p r o b le m s in v o lv in g lo c a l in p u t / o u t p u t r e p r e s e n t a t io n s a n d n o n - r e p e a t in g in p u t p a t t e r n s
( s e e H o c h r e it e r 1 9 9 1 a n d S ilv a e t a l. 1 9 9 6 ) . T h e n e x t s e c t io n s h o w s h o w t o d o it r ig h t .
4 L O N G S H O R T - T E R M M E M O R Y
M e m o r y c e l l s a n d g a t e u n i t s . T o c o n s t r u c t a n a r c h it e c t u r e t h a t a llo w s fo r c o n s t a n t e r r o r (cid:13) o w
t h r o u g h s p e c ia l, s e lf- c o n n e c t e d u n it s w it h o u t t h e d is a d v a n t a g e s o f t h e n a iv e a p p r o a c h , w e e x t e n d
t h e c o n s t a n t e r r o r c a r r o u s e l C E C e m b o d ie d b y t h e s e lf- c o n n e c t e d , lin e a r u n it j fr o m S e c t io n 3 .2
b y in t r o d u c in g a d d it io n a l fe a t u r e s . A m u lt ip lic a t iv e in p u t g a t e u n it is in t r o d u c e d t o p r o t e c t t h e
m e m o r y c o n t e n t s s t o r e d in j fr o m p e r t u r b a t io n b y ir r e le v a n t in p u t s . L ik e w is e , a m u lt ip lic a t iv e
o u t p u t g a t e u n it is in t r o d u c e d w h ic h p r o t e c t s o t h e r u n it s fr o m p e r t u r b a t io n b y c u r r e n t ly ir r e le v a n t
m e m o r y c o n t e n t s s t o r e d in j .
T h e r e s u lt in g , m o r e c o m p le x u n it is c a lle d a m e m o r y c e ll ( s e e F ig u r e 1 ) . T h e j - t h m e m o r y c e ll
is d e n o t e d c . E a c h m e m o r y c e ll is b u ilt a r o u n d a c e n t r a l lin e a r u n it w it h a (cid:12) x e d s e lf- c o n n e c t io n j
( t h e C E C ) . I n a d d it io n t o n e t , c g e t s in p u t fr o m a m u lt ip lic a t iv e u n it o u t ( t h e \ o u t p u t g a t e " ) , c j j j
a n d fr o m a n o t h e r m u lt ip lic a t iv e u n it i n ( t h e \ in p u t g a t e " ) . i n 's a c t iv a t io n a t t im e t is d e n o t e d j j
in o u t j j b y y ( t ) , o u t 's b y y ( t ) . W e h a v e j
o u t in j j
( t ) ) ; y ( t ) = f ( n e t ( t ) ) ; y ( t ) = f ( n e t o u t in in o u tj j j j
6

| w h e | r e |     |     |     |     |     | X   |     |     |     |     |
| ----- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
u
|     |     |     |     |     | n e t | o u t ( t ) = | w   | o u t u y | ( t (cid:0) 1 ) | ;   |     |
| --- | --- | --- | --- | --- | ----- | ------------- | --- | --------- | --------------- | --- | --- |
|     |     |     |     |     |       | j             |     | j         |                 |     |     |
u
a n d
X
u
|     |     |     |     |     | n e | t in j ( t ) = | w   | in j u y | ( t (cid:0) 1 ) : |     |     |
| --- | --- | --- | --- | --- | --- | -------------- | --- | -------- | ----------------- | --- | --- |
u
| W e | a ls o h a | v e |     |     |     |     |     |     |     |     |     |
| --- | ---------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
X
|     |     |     |     |     | n   | e t ( t ) = | w   | y u ( | t (cid:0) 1 ) : |     |     |
| --- | --- | --- | --- | --- | --- | ----------- | --- | ----- | --------------- | --- | --- |
|     |     |     |     |     |     | c j         |     | c j u |                 |     |     |
u
T h e s u m m a t io n in d ic e s u m a y s t a n d fo r in p u t u n it s , g a t e u n it s , m e m o r y c e lls , o r e v e n c o n v e n t io n a l
h id d e n u n it s if t h e r e a r e a n y ( s e e a ls o p a r a g r a p h o n \ n e t w o r k t o p o lo g y " b e lo w ) . A ll t h e s e d i(cid:11) e r e n t
t y p e s o f u n it s m a y c o n v e y u s e fu l in fo r m a t io n a b o u t t h e c u r r e n t s t a t e o f t h e n e t . F o r in s t a n c e ,
a n in p u t g a t e ( o u t p u t g a t e ) m a y u s e in p u t s fr o m o t h e r m e m o r y c e lls t o d e c id e w h e t h e r t o s t o r e
( a c c e s s ) c e r t a in in fo r m a t io n in it s m e m o r y c e ll. T h e r e e v e n m a y b e r e c u r r e n t s e lf- c o n n e c t io n s lik e
w c j c j . I t is u p t o t h e u s e r t o d e (cid:12) n e t h e n e t w o r k t o p o lo g y . S e e F ig u r e 2 fo r a n e x a m p le .
c
| A   | t t im e | t , c j 's | o u t p u | t y j ( | t ) is c | o m p u t e d | a s         |           |           |     |     |
| --- | -------- | ---------- | --------- | ------- | -------- | ------------- | ----------- | --------- | --------- | --- | --- |
|     |          |            |           |         |          | y c j ( t ) = | y o u t j ( | t ) h ( s | ( t ) ) ; |     |     |
c j
| w h e | r e t h e \ | in t e r n | a l s t a t | e " s c j | ( t ) is |     |     |     |         |         |     |
| ----- | ----------- | ---------- | ----------- | --------- | -------- | --- | --- | --- | ------- | ------- | --- |
|       |             |            |             |           |          |     |     |     | (cid:0) | (cid:1) |     |
in j
|     |     |     | s c j ( 0 | ) = 0 ; s | c j ( t ) | = s c j ( t | (cid:0) 1 ) + | y ( t ) | g n e t c | j ( t ) fo r t > 0 : |     |
| --- | --- | --- | --------- | --------- | --------- | ----------- | ------------- | ------- | --------- | -------------------- | --- |
T h e d i(cid:11) e r e n t ia b le fu n c t io n g s q u a s h e s n e t c j ; t h e d i(cid:11) e r e n t ia b le fu n c t io n h s c a le s m e m o r y c e ll
| o u t p | u t s c o | m p u t e d | fr o m | t h e in | t e r n a l | s t a t e s | .   |     |     |     |     |
| ------- | --------- | ----------- | ------ | -------- | ----------- | ----------- | --- | --- | --- | --- | --- |
|         |           |             |        |          |             |             | c j |     |     |     |     |
yin yc
|     | net |     |     |     |     | s   | =s  | + g |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     |     |     |     |     |     |     |     | j   | j   |     |
|     |     | c   |     |     |     | c   | c   |     |     |     |     |
|     |     | j   |     |     |     |     | j   | j   |     |     |     |
1.0
|     |     |     | g   |     | g   | yin |     |     | h   | h yout |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ------ | --- |
j j
w
ic
w
|     |     |     |     | yin |     |     |     |     | yout |     | j   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | ---- | --- | --- |
|     | c   | i   |     | j   |     |     |     |     |      | j   |     |
j
net net
|     |     |     |     |     |     |     | in  |     |     |     | out |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     |     |     |     |     |     |     | j   |     |     | j   |
|     |     |     | w   |     |     |     |     |     | w   |     |     |
|     |     |     |     | ini |     |     |     |     | out | i   |     |
|     |     |     |     | j   |     |     |     |     | j   |     |     |
F ig u r e 1 : A r c h it e c t u r e o f m e m o r y c e ll c ( t h e b o x ) a n d it s g a t e u n it s i n ; o u t . T h e s e lf- r e c u r r e n t
|     |     |     |     |     |     | j   |     |     |     | j j |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
c o n n e c t io n ( w it h w e ig h t 1 .0 ) in d ic a t e s fe e d b a c k w it h a d e la y o f 1 t im e s t e p . I t b u ild s t h e b a s is o f
t h e \ c o n s t a n t e r r o r c a r r o u s e l" C E C . T h e g a t e u n it s o p e n a n d c lo s e a c c e s s t o C E C . S e e t e x t a n d
| a p p e | n d ix A | .1 fo r | d e t a ils | .   |     |     |     |     |     |     |     |
| ------- | -------- | ------- | ----------- | --- | --- | --- | --- | --- | --- | --- | --- |
W h y g a t e u n i t s ? T o a v o id in p u t w e ig h t c o n (cid:13) ic t s , i n j c o n t r o ls t h e e r r o r (cid:13) o w t o m e m o r y c e ll
c j 's in p u t c o n n e c t io n s w c j i . T o c ir c u m v e n t c j 's o u t p u t w e ig h t c o n (cid:13) ic t s , o u t j c o n t r o ls t h e e r r o r
(cid:13) o w fr o m u n it j 's o u t p u t c o n n e c t io n s . I n o t h e r w o r d s , t h e n e t c a n u s e i n j t o d e c id e w h e n t o k e e p
o r o v e r r id e in fo r m a t io n in m e m o r y c e ll c , a n d o u t t o d e c id e w h e n t o a c c e s s m e m o r y c e ll c a n d
|       |           |             |           |           |         | j          |             | j       |              |             | j   |
| ----- | --------- | ----------- | --------- | --------- | ------- | ---------- | ----------- | ------- | ------------ | ----------- | --- |
| w h e | n t o p r | e v e n t o | t h e r u | n it s fr | o m b e | in g p e r | t u r b e d | b y c j | ( s e e F ig | u r e 1 ) . |     |
E r r o r s ig n a ls t r a p p e d w it h in a m e m o r y c e ll's C E C c a n n o t c h a n g e { b u t d i(cid:11) e r e n t e r r o r s ig n a ls
(cid:13) o w in g in t o t h e c e ll ( a t d i(cid:11) e r e n t t im e s ) v ia it s o u t p u t g a t e m a y g e t s u p e r im p o s e d . T h e o u t p u t
g a t e w ill h a v e t o le a r n w h ic h e r r o r s t o t r a p in it s C E C , b y a p p r o p r ia t e ly s c a lin g t h e m . T h e in p u t
7

g a t e w ill h a v e t o le a r n w h e n t o r e le a s e e r r o r s , a g a in b y a p p r o p r ia t e ly s c a lin g t h e m . E s s e n t ia lly ,
t h e m u lt ip lic a t iv e g a t e u n it s o p e n a n d c lo s e a c c e s s t o c o n s t a n t e r r o r (cid:13) o w t h r o u g h C E C .
D is t r ib u t e d o u t p u t r e p r e s e n t a t io n s t y p ic a lly d o r e q u ir e o u t p u t g a t e s . N o t a lw a y s a r e b o t h
g a t e t y p e s n e c e s s a r y , t h o u g h | o n e m a y b e s u (cid:14) c ie n t . F o r in s t a n c e , in E x p e r im e n t s 2 a a n d 2 b in
S e c t io n 5 , it w ill b e p o s s ib le t o u s e in p u t g a t e s o n ly . I n fa c t , o u t p u t g a t e s a r e n o t r e q u ir e d in c a s e
o f lo c a l o u t p u t e n c o d in g | p r e v e n t in g m e m o r y c e lls fr o m p e r t u r b in g a lr e a d y le a r n e d o u t p u t s c a n
b e d o n e b y s im p ly s e t t in g t h e c o r r e s p o n d in g w e ig h t s t o z e r o . E v e n in t h is c a s e , h o w e v e r , o u t p u t
g a t e s c a n b e b e n e (cid:12) c ia l: t h e y p r e v e n t t h e n e t 's a t t e m p t s a t s t o r in g lo n g t im e la g m e m o r ie s ( w h ic h
a r e u s u a lly h a r d t o le a r n ) fr o m p e r t u r b in g a c t iv a t io n s r e p r e s e n t in g e a s ily le a r n a b le s h o r t t im e la g
m e m o r ie s . ( T h is w ill p r o v e q u it e u s e fu l in E x p e r im e n t 1 , fo r in s t a n c e .)
N e t w o r k t o p o l o g y . W e u s e n e t w o r k s w it h o n e in p u t la y e r , o n e h id d e n la y e r , a n d o n e o u t p u t
la y e r . T h e ( fu lly ) s e lf- c o n n e c t e d h id d e n la y e r c o n t a in s m e m o r y c e lls a n d c o r r e s p o n d in g g a t e u n it s
( fo r c o n v e n ie n c e , w e r e fe r t o b o t h m e m o r y c e lls a n d g a t e u n it s a s b e in g lo c a t e d in t h e h id d e n
la y e r ) . T h e h id d e n la y e r m a y a ls o c o n t a in \ c o n v e n t io n a l" h id d e n u n it s p r o v id in g in p u t s t o g a t e
u n it s a n d m e m o r y c e lls . A ll u n it s ( e x c e p t fo r g a t e u n it s ) in a ll la y e r s h a v e d ir e c t e d c o n n e c t io n s
( s e r v e a s in p u t s ) t o a ll u n it s in t h e la y e r a b o v e ( o r t o a ll h ig h e r la y e r s { E x p e r im e n t s 2 a a n d 2 b ) .
M e m o r y c e l l b l o c k s . S m e m o r y c e lls s h a r in g t h e s a m e in p u t g a t e a n d t h e s a m e o u t p u t g a t e
fo r m a s t r u c t u r e c a lle d a \ m e m o r y c e ll b lo c k o f s iz e S " . M e m o r y c e ll b lo c k s fa c ilit a t e in fo r m a t io n
s t o r a g e | a s w it h c o n v e n t io n a l n e u r a l n e t s , it is n o t s o e a s y t o c o d e a d is t r ib u t e d in p u t w it h in a
s in g le c e ll. S in c e e a c h m e m o r y c e ll b lo c k h a s a s m a n y g a t e u n it s a s a s in g le m e m o r y c e ll ( n a m e ly
t w o ) , t h e b lo c k a r c h it e c t u r e c a n b e e v e n s lig h t ly m o r e e (cid:14) c ie n t ( s e e p a r a g r a p h \ c o m p u t a t io n a l
c o m p le x it y " ) . A m e m o r y c e ll b lo c k o f s iz e 1 is ju s t a s im p le m e m o r y c e ll. I n t h e e x p e r im e n t s
( S e c t io n 5 ) , w e w ill u s e m e m o r y c e ll b lo c k s o f v a r io u s s iz e s .
L e a r n i n g . W e u s e a v a r ia n t o f R T R L ( e .g ., R o b in s o n a n d F a lls id e 1 9 8 7 ) w h ic h p r o p e r ly t a k e s
in t o a c c o u n t t h e a lt e r e d , m u lt ip lic a t iv e d y n a m ic s c a u s e d b y in p u t a n d o u t p u t g a t e s . H o w e v e r , t o
e n s u r e n o n - d e c a y in g e r r o r b a c k p r o p t h r o u g h in t e r n a l s t a t e s o f m e m o r y c e lls , a s w it h t r u n c a t e d
B P T T ( e .g ., W illia m s a n d P e n g 1 9 9 0 ) , e r r o r s a r r iv in g a t \ m e m o r y c e ll n e t in p u t s " ( fo r c e ll c , t h is j
in c lu d e s n e t , n e t , n e t ) d o n o t g e t p r o p a g a t e d b a c k fu r t h e r in t im e ( a lt h o u g h t h e y d o s e r v e c in o u t j j j
2
t o c h a n g e t h e in c o m in g w e ig h t s ) . O n ly w it h in m e m o r y c e lls , e r r o r s a r e p r o p a g a t e d b a c k t h r o u g h
p r e v io u s in t e r n a l s t a t e s s . T o v is u a liz e t h is : o n c e a n e r r o r s ig n a l a r r iv e s a t a m e m o r y c e ll o u t p u t , c j
0
it g e t s s c a le d b y o u t p u t g a t e a c t iv a t io n a n d h . T h e n it is w it h in t h e m e m o r y c e ll's C E C , w h e r e it
c a n (cid:13) o w b a c k in d e (cid:12) n it e ly w it h o u t e v e r b e in g s c a le d . O n ly w h e n it le a v e s t h e m e m o r y c e ll t h r o u g h
0
t h e in p u t g a t e a n d g , it is s c a le d o n c e m o r e b y in p u t g a t e a c t iv a t io n a n d g . I t t h e n s e r v e s t o
c h a n g e t h e in c o m in g w e ig h t s b e fo r e it is t r u n c a t e d ( s e e a p p e n d ix fo r e x p lic it fo r m u la e ) .
C o m p u t a t i o n a l c o m p l e x i t y . A s w it h M o z e r 's fo c u s e d r e c u r r e n t b a c k p r o p a lg o r it h m ( M o z e r
@ s c j
1 9 8 9 ) , o n ly t h e d e r iv a t iv e s n e e d t o b e s t o r e d a n d u p d a t e d . H e n c e t h e L S T M a lg o r it h m is
@ w il
v e r y e (cid:14) c ie n t , w it h a n e x c e lle n t u p d a t e c o m p le x it y o f O ( W ) , w h e r e W t h e n u m b e r o f w e ig h t s ( s e e
d e t a ils in a p p e n d ix A .1 ) . H e n c e , L S T M a n d B P T T fo r fu lly r e c u r r e n t n e t s h a v e t h e s a m e u p d a t e
c o m p le x it y p e r t im e s t e p ( w h ile R T R L 's is m u c h w o r s e ) . U n lik e fu ll B P T T , h o w e v e r , L S T M is
3
: t h e r e is n o n e e d t o s t o r e a c t iv a t io n v a lu e s o b s e r v e d d u r in g s e q u e n c e lo c a l in s p a c e a n d t im e
p r o c e s s in g in a s t a c k w it h p o t e n t ia lly u n lim it e d s iz e .
A b u s e p r o b l e m a n d s o l u t i o n s . I n t h e b e g in n in g o f t h e le a r n in g p h a s e , e r r o r r e d u c t io n
m a y b e p o s s ib le w it h o u t s t o r in g in fo r m a t io n o v e r t im e . T h e n e t w o r k w ill t h u s t e n d t o a b u s e
m e m o r y c e lls , e .g ., a s b ia s c e lls ( i.e ., it m ig h t m a k e t h e ir a c t iv a t io n s c o n s t a n t a n d u s e t h e o u t g o in g
c o n n e c t io n s a s a d a p t iv e t h r e s h o ld s fo r o t h e r u n it s ) . T h e p o t e n t ia l d i(cid:14) c u lt y is : it m a y t a k e a
lo n g t im e t o r e le a s e a b u s e d m e m o r y c e lls a n d m a k e t h e m a v a ila b le fo r fu r t h e r le a r n in g . A s im ila r
\ a b u s e p r o b le m " a p p e a r s if t w o m e m o r y c e lls s t o r e t h e s a m e ( r e d u n d a n t ) in fo r m a t io n . T h e r e a r e
a t le a s t t w o s o lu t io n s t o t h e a b u s e p r o b le m : ( 1 ) S e q u e n t ia l n e t w o r k c o n s t r u c t io n ( e .g ., F a h lm a n
1 9 9 1 ) : a m e m o r y c e ll a n d t h e c o r r e s p o n d in g g a t e u n it s a r e a d d e d t o t h e n e t w o r k w h e n e v e r t h e
2 F o r in t r a -c e llu la r b a c k p r o p in a q u it e d i(cid:11) e r e n t c o n t e x t s e e a ls o D o y a a n d Y o s h iz a w a ( 1 9 8 9 ) .
3 F o llo w in g S c h m id h u b e r ( 1 9 8 9 ) , w e s a y t h a t a r e c u r r e n t n e t a lg o r it h m is lo c a l in s p a c e if t h e u p d a t e c o m p le x ity
p e r t im e s t e p a n d w e ig h t d o e s n o t d e p e n d o n n e tw o r k s iz e . W e s a y t h a t a m e t h o d is lo c a l in tim e if it s s t o r a g e
r e q u ir e m e n t s d o n o t d e p e n d o n in p u t s e q u e n c e le n g t h . F o r in s t a n c e , R T R L is lo c a l in t im e b u t n o t in s p a c e . B P T T
is lo c a l in s p a c e b u t n o t in t im e .
8

output
out 1 out 2
cell1 cell2 cell1 cell 2
hidden
block block block block
1 1 2 2
in 1 in 2
input
F ig u r e 2 : E x a m p le o f a n e t w it h 8 in p u t u n it s , 4 o u t p u t u n it s , a n d 2 m e m o r y c e ll b lo c k s o f s iz e 2 .
i n 1 m a r k s t h e in p u t g a t e , o u t 1 m a r k s t h e o u t p u t g a t e , a n d c e l l 1 = b l o c k 1 m a r k s t h e (cid:12) r s t m e m o r y
c e ll o f b lo c k 1 . c e l l 1 = b l o c k 1 's a r c h it e c t u r e is id e n t ic a l t o t h e o n e in F ig u r e 1 , w it h g a t e u n it s
i n 1 a n d o u t 1 ( n o t e t h a t b y r o t a t in g F ig u r e 1 b y 9 0 d e g r e e s a n t i- c lo c k w is e , it w ill m a t c h w it h t h e
c o r r e s p o n d in g p a r t s o f F ig u r e 1 ) . T h e e x a m p le a s s u m e s d e n s e c o n n e c t iv it y : e a c h g a t e u n it a n d
e a c h m e m o r y c e ll s e e a ll n o n - o u t p u t u n it s . F o r s im p lic it y , h o w e v e r , o u t g o in g w e ig h t s o f o n ly
o n e t y p e o f u n it a r e s h o w n fo r e a c h la y e r . W it h t h e e (cid:14) c ie n t , t r u n c a t e d u p d a t e r u le , e r r o r (cid:13) o w s
o n ly t h r o u g h c o n n e c t io n s t o o u t p u t u n it s , a n d t h r o u g h (cid:12) x e d s e lf- c o n n e c t io n s w it h in c e ll b lo c k s ( n o t
s h o w n h e r e | s e e F ig u r e 1 ) . E r r o r (cid:13) o w is t r u n c a t e d o n c e it \ w a n t s " t o le a v e m e m o r y c e lls o r
g a t e u n it s . T h e r e fo r e , n o c o n n e c t io n s h o w n a b o v e s e r v e s t o p r o p a g a t e e r r o r b a c k t o t h e u n it fr o m
w h ic h t h e c o n n e c t io n o r ig in a t e s ( e x c e p t fo r c o n n e c t io n s t o o u t p u t u n it s ) , a lt h o u g h t h e c o n n e c t io n s
t h e m s e lv e s a r e m o d i(cid:12) a b le . T h a t 's w h y t h e t r u n c a t e d L S T M a lg o r it h m is s o e (cid:14) c ie n t , d e s p it e it s
a b ilit y t o b r id g e v e r y lo n g t im e la g s . S e e t e x t a n d a p p e n d ix A .1 fo r d e t a ils . F ig u r e 2 a c t u a lly s h o w s
t h e a r c h it e c t u r e u s e d fo r E x p e r im e n t 6 a | o n ly t h e b ia s o f t h e n o n - in p u t u n it s is o m it t e d .
e r r o r s t o p s d e c r e a s in g ( s e e E x p e r im e n t 2 in S e c t io n 5 ) . ( 2 ) O u t p u t g a t e b ia s : e a c h o u t p u t g a t e g e t s
a n e g a t iv e in it ia l b ia s , t o p u s h in it ia l m e m o r y c e ll a c t iv a t io n s t o w a r d s z e r o . M e m o r y c e lls w it h
m o r e n e g a t iv e b ia s a u t o m a t ic a lly g e t \ a llo c a t e d " la t e r ( s e e E x p e r im e n t s 1 , 3 , 4 , 5 , 6 in S e c t io n 5 ) .
I n t e r n a l s t a t e d r i f t a n d r e m e d i e s . I f m e m o r y c e ll c 's in p u t s a r e m o s t ly p o s it iv e o r m o s t ly j
n e g a t iv e , t h e n it s in t e r n a l s t a t e s w ill t e n d t o d r ift a w a y o v e r t im e . T h is is p o t e n t ia lly d a n g e r o u s , j
0
fo r t h e h ( s ) w ill t h e n a d o p t v e r y s m a ll v a lu e s , a n d t h e g r a d ie n t w ill v a n is h . O n e w a y t o c ir - j
c u m v e n t t h is p r o b le m is t o c h o o s e a n a p p r o p r ia t e fu n c t io n h . B u t h ( x ) = x , fo r in s t a n c e , h a s t h e
d is a d v a n t a g e o f u n r e s t r ic t e d m e m o r y c e ll o u t p u t r a n g e . O u r s im p le b u t e (cid:11) e c t iv e w a y o f s o lv in g
d r ift p r o b le m s a t t h e b e g in n in g o f le a r n in g is t o in it ia lly b ia s t h e in p u t g a t e i n t o w a r d s z e r o . j
0 in j A lt h o u g h t h e r e is a t r a d e o (cid:11) b e t w e e n t h e m a g n it u d e s o f h ( s ) o n t h e o n e h a n d a n d o f y a n d j
0
f o n t h e o t h e r , t h e p o t e n t ia l n e g a t iv e e (cid:11) e c t o f in p u t g a t e b ia s is n e g lig ib le c o m p a r e d t o t h e o n e in j
o f t h e d r ift in g e (cid:11) e c t . W it h lo g is t ic s ig m o id a c t iv a t io n fu n c t io n s , t h e r e a p p e a r s t o b e n o n e e d fo r
(cid:12) n e - t u n in g t h e in it ia l b ia s , a s c o n (cid:12) r m e d b y E x p e r im e n t s 4 a n d 5 in S e c t io n 5 .4 .
5 E X P E R I M E N T S
I n t r o d u c t i o n . W h ic h t a s k s a r e a p p r o p r ia t e t o d e m o n s t r a t e t h e q u a lit y o f a n o v e l lo n g t im e la g
9

a lg o r it h m ? F ir s t o f a ll, m in im a l t im e la g s b e t w e e n r e le v a n t in p u t s ig n a ls a n d c o r r e s p o n d in g t e a c h e r
s ig n a ls m u s t b e lo n g fo r a ll t r a in in g s e q u e n c e s . I n fa c t , m a n y p r e v io u s r e c u r r e n t n e t a lg o r it h m s
s o m e t im e s m a n a g e t o g e n e r a liz e fr o m v e r y s h o r t t r a in in g s e q u e n c e s t o v e r y lo n g t e s t s e q u e n c e s .
S e e , e .g ., P o lla c k ( 1 9 9 1 ) . B u t a r e a l lo n g t im e la g p r o b le m d o e s n o t h a v e a n y s h o r t t im e la g
e x e m p la r s in t h e t r a in in g s e t . F o r in s t a n c e , E lm a n 's t r a in in g p r o c e d u r e , B P T T , o (cid:15) in e R T R L ,
o n lin e R T R L , e t c ., fa il m is e r a b ly o n r e a l lo n g t im e la g p r o b le m s . S e e , e .g ., H o c h r e it e r ( 1 9 9 1 ) a n d
M o z e r ( 1 9 9 2 ) . A s e c o n d im p o r t a n t r e q u ir e m e n t is t h a t t h e t a s k s s h o u ld b e c o m p le x e n o u g h s u c h
t h a t t h e y c a n n o t b e s o lv e d q u ic k ly b y s im p le - m in d e d s t r a t e g ie s s u c h a s r a n d o m w e ig h t g u e s s in g .
G u e s s i n g c a n o u t p e r f o r m m a n y l o n g t i m e l a g a l g o r i t h m s . R e c e n t ly w e d is c o v e r e d
( S c h m id h u b e r a n d H o c h r e it e r 1 9 9 6 , H o c h r e it e r a n d S c h m id h u b e r 1 9 9 6 , 1 9 9 7 ) t h a t m a n y lo n g
t im e la g t a s k s u s e d in p r e v io u s w o r k c a n b e s o lv e d m o r e q u ic k ly b y s im p le r a n d o m w e ig h t g u e s s in g
t h a n b y t h e p r o p o s e d a lg o r it h m s . F o r in s t a n c e , g u e s s in g s o lv e d a v a r ia n t o f B e n g io a n d F r a s c o n i's
4
\ p a r it y p r o b le m " ( 1 9 9 4 ) p r o b le m m u c h fa s t e r t h a n t h e s e v e n m e t h o d s t e s t e d b y B e n g io e t a l.
( 1 9 9 4 ) a n d B e n g io a n d F r a s c o n i ( 1 9 9 4 ) . S im ila r ly fo r s o m e o f M ille r a n d G ile s ' p r o b le m s ( 1 9 9 3 ) . O f
c o u r s e , t h is d o e s n o t m e a n t h a t g u e s s in g is a g o o d a lg o r it h m . I t ju s t m e a n s t h a t s o m e p r e v io u s ly
u s e d p r o b le m s a r e n o t e x t r e m e ly a p p r o p r ia t e t o d e m o n s t r a t e t h e q u a lit y o f p r e v io u s ly p r o p o s e d
a lg o r it h m s .
W h a t ' s c o m m o n t o E x p e r i m e n t s 1 { 6 . A ll o u r e x p e r im e n t s ( e x c e p t fo r E x p e r im e n t 1 )
in v o lv e lo n g m in im a l t im e la g s | t h e r e a r e n o s h o r t t im e la g t r a in in g e x e m p la r s fa c ilit a t in g
le a r n in g . S o lu t io n s t o m o s t o f o u r t a s k s a r e s p a r s e in w e ig h t s p a c e . T h e y r e q u ir e e it h e r m a n y
p a r a m e t e r s / in p u t s o r h ig h w e ig h t p r e c is io n , s u c h t h a t r a n d o m w e ig h t g u e s s in g b e c o m e s in fe a s ib le .
W e a lw a y s u s e o n - lin e le a r n in g ( a s o p p o s e d t o b a t c h le a r n in g ) , a n d lo g is t ic s ig m o id s a s a c t i-
v a t io n fu n c t io n s . F o r E x p e r im e n t s 1 a n d 2 , in it ia l w e ig h t s a r e c h o s e n in t h e r a n g e [(cid:0) 0 :2 ; 0 :2 ], fo r
t h e o t h e r e x p e r im e n t s in [(cid:0) 0 :1 ; 0 :1 ]. T r a in in g s e q u e n c e s a r e g e n e r a t e d r a n d o m ly a c c o r d in g t o t h e
v a r io u s t a s k d e s c r ip t io n s . I n s lig h t d e v ia t io n fr o m t h e n o t a t io n in A p p e n d ix A 1 , e a c h d is c r e t e
t im e s t e p o f e a c h in p u t s e q u e n c e in v o lv e s t h r e e p r o c e s s in g s t e p s : ( 1 ) u s e c u r r e n t in p u t t o s e t t h e
in p u t u n it s . ( 2 ) C o m p u t e a c t iv a t io n s o f h id d e n u n it s ( in c lu d in g in p u t g a t e s , o u t p u t g a t e s , m e m -
o r y c e lls ) . ( 3 ) C o m p u t e o u t p u t u n it a c t iv a t io n s . E x c e p t fo r E x p e r im e n t s 1 , 2 a , a n d 2 b , s e q u e n c e
e le m e n t s a r e r a n d o m ly g e n e r a t e d o n - lin e , a n d e r r o r s ig n a ls a r e g e n e r a t e d o n ly a t s e q u e n c e e n d s .
N e t a c t iv a t io n s a r e r e s e t a ft e r e a c h p r o c e s s e d in p u t s e q u e n c e .
F o r c o m p a r is o n s w it h r e c u r r e n t n e t s t a u g h t b y g r a d ie n t d e s c e n t , w e g iv e r e s u lt s o n ly fo r R T R L ,
e x c e p t fo r c o m p a r is o n 2 a , w h ic h a ls o in c lu d e s B P T T . N o t e , h o w e v e r , t h a t u n t r u n c a t e d B P T T ( s e e ,
e .g ., W illia m s a n d P e n g 1 9 9 0 ) c o m p u t e s e x a c t ly t h e s a m e g r a d ie n t a s o (cid:15) in e R T R L . W it h lo n g t im e
la g p r o b le m s , o (cid:15) in e R T R L ( o r B P T T ) a n d t h e o n lin e v e r s io n o f R T R L ( n o a c t iv a t io n r e s e t s , o n lin e
w e ig h t c h a n g e s ) le a d t o a lm o s t id e n t ic a l, n e g a t iv e r e s u lt s ( a s c o n (cid:12) r m e d b y a d d it io n a l s im u la t io n s
in H o c h r e it e r 1 9 9 1 ; s e e a ls o M o z e r 1 9 9 2 ) . T h is is b e c a u s e o (cid:15) in e R T R L , o n lin e R T R L , a n d fu ll
B P T T a ll s u (cid:11) e r b a d ly fr o m e x p o n e n t ia l e r r o r d e c a y .
O u r L S T M a r c h it e c t u r e s a r e s e le c t e d q u it e a r b it r a r ily . I f n o t h in g is k n o w n a b o u t t h e c o m p le x -
it y o f a g iv e n p r o b le m , a m o r e s y s t e m a t ic a p p r o a c h w o u ld b e : s t a r t w it h a v e r y s m a ll n e t c o n s is t in g
o f o n e m e m o r y c e ll. I f t h is d o e s n o t w o r k , t r y t w o c e lls , e t c . A lt e r n a t iv e ly , u s e s e q u e n t ia l n e t w o r k
c o n s t r u c t io n ( e .g ., F a h lm a n 1 9 9 1 ) .
O u t l i n e o f e x p e r i m e n t s .
(cid:15) E x p e r im e n t 1 fo c u s e s o n a s t a n d a r d b e n c h m a r k t e s t fo r r e c u r r e n t n e t s : t h e e m b e d d e d R e b e r
g r a m m a r . S in c e it a llo w s fo r t r a in in g s e q u e n c e s w it h s h o r t t im e la g s , it is n o t a lo n g t im e
la g p r o b le m . W e in c lu d e it b e c a u s e ( 1 ) it p r o v id e s a n ic e e x a m p le w h e r e L S T M 's o u t p u t
g a t e s a r e t r u ly b e n e (cid:12) c ia l, a n d ( 2 ) it is a p o p u la r b e n c h m a r k fo r r e c u r r e n t n e t s t h a t h a s b e e n
u s e d b y m a n y a u t h o r s | w e w a n t t o in c lu d e a t le a s t o n e e x p e r im e n t w h e r e c o n v e n t io n a l
B P T T a n d R T R L d o n o t fa il c o m p le t e ly ( L S T M , h o w e v e r , c le a r ly o u t p e r fo r m s t h e m ) . T h e
e m b e d d e d R e b e r g r a m m a r 's m in im a l t im e la g s r e p r e s e n t a b o r d e r c a s e in t h e s e n s e t h a t it
is s t ill p o s s ib le t o le a r n t o b r id g e t h e m w it h c o n v e n t io n a l a lg o r it h m s . O n ly s lig h t ly lo n g e r
4 It s h o u ld b e m e n t io n e d , h o w e v e r , t h a t d i(cid:11) e r e n t in p u t r e p r e s e n t a t io n s a n d d i(cid:11) e r e n t ty p e s o f n o is e m a y le a d t o
w o r s e g u e s s in g p e r fo r m a n c e ( Y o s h u a B e n g io , p e r s o n a l c o m m u n ic a t io n , 1 9 9 6 ) .
1 0

m in im a l t im e la g s w o u ld m a k e t h is a lm o s t im p o s s ib le . T h e m o r e in t e r e s t in g t a s k s in o u r
| p   | a p e r , | h o w e v e r | , a r e t | h o s e t | h a t R T R L , B | P T T , e t c . c | a n n o t s o | lv e a t a ll. |     |
| --- | --------- | ------------- | --------- | --------- | ----------------- | ----------------- | ------------- | -------------- | --- |
(cid:15) E x p e r im e n t 2 fo c u s e s o n n o is e - fr e e a n d n o is y s e q u e n c e s in v o lv in g n u m e r o u s in p u t s y m b o ls
d is t r a c t in g fr o m t h e fe w im p o r t a n t o n e s . T h e m o s t d i(cid:14) c u lt t a s k ( T a s k 2 c ) in v o lv e s h u n d r e d s
o f d is t r a c t o r s y m b o ls a t r a n d o m p o s it io n s , a n d m in im a l t im e la g s o f 1 0 0 0 s t e p s . L S T M s o lv e s
it , w h ile B P T T a n d R T R L a lr e a d y fa il in c a s e o f 1 0 - s t e p m in im a l t im e la g s ( s e e a ls o , e .g .,
H o c h r e it e r 1 9 9 1 a n d M o z e r 1 9 9 2 ) . F o r t h is r e a s o n R T R L a n d B P T T a r e o m it t e d in t h e
r e m a in in g , m o r e c o m p le x e x p e r im e n t s , a ll o f w h ic h in v o lv e m u c h lo n g e r t im e la g s .
(cid:15) E x p e r im e n t 3 a d d r e s s e s lo n g t im e la g p r o b le m s w it h n o is e a n d s ig n a l o n t h e s a m e in p u t
lin e . E x p e r im e n t s 3 a / 3 b fo c u s o n B e n g io e t a l.'s 1 9 9 4 \ 2 - s e q u e n c e p r o b le m " . B e c a u s e
t h is p r o b le m a c t u a lly c a n b e s o lv e d q u ic k ly b y r a n d o m w e ig h t g u e s s in g , w e a ls o in c lu d e a
fa r m o r e d i(cid:14) c u lt 2 - s e q u e n c e p r o b le m ( 3 c ) w h ic h r e q u ir e s t o le a r n r e a l- v a lu e d , c o n d it io n a l
| e   | x p e c t a | t io n s o | f n o is y | t a r g e | t s , g iv e n t h e | in p u t s . |     |     |     |
| --- | ----------- | ---------- | ---------- | --------- | -------------------- | ------------ | --- | --- | --- |
(cid:15) E x p e r im e n t s 4 a n d 5 in v o lv e d is t r ib u t e d , c o n t in u o u s - v a lu e d in p u t r e p r e s e n t a t io n s a n d r e q u ir e
le a r n in g t o s t o r e p r e c is e , r e a l v a lu e s fo r v e r y lo n g t im e p e r io d s . R e le v a n t in p u t s ig n a ls
c a n o c c u r a t q u it e d i(cid:11) e r e n t p o s it io n s in in p u t s e q u e n c e s . A g a in m in im a l t im e la g s in v o lv e
h u n d r e d s o f s t e p s . S im ila r t a s k s n e v e r h a v e b e e n s o lv e d b y o t h e r r e c u r r e n t n e t a lg o r it h m s .
(cid:15) E x p e r im e n t 6 in v o lv e s t a s k s o f a d i(cid:11) e r e n t c o m p le x t y p e t h a t a ls o h a s n o t b e e n s o lv e d b y
o t h e r r e c u r r e n t n e t a lg o r it h m s . A g a in , r e le v a n t in p u t s ig n a ls c a n o c c u r a t q u it e d i(cid:11) e r e n t
p o s it io n s in in p u t s e q u e n c e s . T h e e x p e r im e n t s h o w s t h a t L S T M c a n e x t r a c t in fo r m a t io n
| c   | o n v e y e | d b y t h | e t e m | p o r a l | o r d e r o f w id e | ly s e p a r a t e d | in p u t s . |     |     |
| --- | ----------- | --------- | ------- | --------- | -------------------- | -------------------- | ------------ | --- | --- |
S u b s e c t io n 5 .7 w ill p r o v id e a d e t a ile d s u m m a r y o f e x p e r im e n t a l c o n d it io n s in t w o t a b le s fo r
r e fe r e n c e .
5 . 1 E X P E R I M E N T 1 : E M B E D D E D R E B E R G R A M M A R
T a s k . O u r (cid:12) r s t t a s k is t o le a r n t h e \ e m b e d d e d R e b e r g r a m m a r " , e .g . S m it h a n d Z ip s e r ( 1 9 8 9 ) ,
C le e r e m a n s e t a l. ( 1 9 8 9 ) , a n d F a h lm a n ( 1 9 9 1 ) . S in c e it a llo w s fo r t r a in in g s e q u e n c e s w it h s h o r t
t im e la g s ( o f a s fe w a s 9 s t e p s ) , it is n o t a lo n g t im e la g p r o b le m . W e in c lu d e it fo r t w o r e a s o n s : ( 1 )
it is a p o p u la r r e c u r r e n t n e t b e n c h m a r k u s e d b y m a n y a u t h o r s | w e w a n t e d t o h a v e a t le a s t o n e
e x p e r im e n t w h e r e R T R L a n d B P T T d o n o t fa il c o m p le t e ly , a n d ( 2 ) it s h o w s n ic e ly h o w o u t p u t
| g a t e s c | a n b e | b e n e (cid:12) c | ia l. |     |     |     |     |     |     |
| ----------- | ------- | ------------------ | ----- | --- | --- | --- | --- | --- | --- |
S
X
REBER
GRAMMAR
|     |     |     |     |     |     |     | T   |       | T   |
| --- | --- | --- | --- | --- | --- | --- | --- | ----- | --- |
|     | T   |     |     |     | S   |     |     |       |     |
|     |     |     |     |     |     | B   |     |       | E   |
| B   |     |     |     |     |     | E   |     |       |     |
|     |     |     | X   | P   |     |     |     |       |     |
|     |     |     |     |     |     |     | P   |       | P   |
|     | P   |     |     |     | V   |     |     | REBER |     |
V
GRAMMAR
T
|          |       |              |           |         |                | F ig u r e 4  | : T r a n s it | io n d ia g r a m fo r      | t h e e m b e d d e d |
| -------- | ----- | ------------ | --------- | ------- | -------------- | ------------- | -------------- | --------------------------- | --------------------- |
|          |       |              |           |         |                | R e b e r g r | a m m a r .    | E a c h b o x r e p r e s e | n t s a c o p y o f   |
| F ig u r | e 3 : | T r a n s it | io n d ia | g r a m | fo r t h e R e | b e r         |                |                             |                       |
g r a m m a r . t h e R e b e r g r a m m a r ( s e e F ig u r e 3 ) .
S t a r t in g a t t h e le ft m o s t n o d e o f t h e d ir e c t e d g r a p h in F ig u r e 4 , s y m b o l s t r in g s a r e g e n e r a t e d
s e q u e n t ia lly ( b e g in n in g w it h t h e e m p t y s t r in g ) b y fo llo w in g e d g e s | a n d a p p e n d in g t h e a s s o c ia t e d
1 1

s y m b o ls t o t h e c u r r e n t s t r in g | u n t il t h e r ig h t m o s t n o d e is r e a c h e d . E d g e s a r e c h o s e n r a n d o m ly
if t h e r e is a c h o ic e ( p r o b a b ilit y : 0 .5 ) . T h e n e t 's t a s k is t o r e a d s t r in g s , o n e s y m b o l a t a t im e ,
a n d t o p e r m a n e n t ly p r e d ic t t h e n e x t s y m b o l ( e r r o r s ig n a ls o c c u r a t e v e r y t im e s t e p ) . T o c o r r e c t ly
p r e d ic t t h e s y m b o l b e fo r e la s t , t h e n e t h a s t o r e m e m b e r t h e s e c o n d s y m b o l.
C o m p a r i s o n . W e c o m p a r e L S T M t o \ E lm a n n e t s t r a in e d b y E lm a n 's t r a in in g p r o c e d u r e "
( E L M ) ( r e s u lt s t a k e n fr o m C le e r e m a n s e t a l. 1 9 8 9 ) , F a h lm a n 's \ R e c u r r e n t C a s c a d e - C o r r e la t io n "
( R C C ) ( r e s u lt s t a k e n fr o m F a h lm a n 1 9 9 1 ) , a n d R T R L ( r e s u lt s t a k e n fr o m S m it h a n d Z ip s e r ( 1 9 8 9 ) ,
w h e r e o n ly t h e fe w s u c c e s s fu l t r ia ls a r e lis t e d ) . I t s h o u ld b e m e n t io n e d t h a t S m it h a n d Z ip s e r
a c t u a lly m a k e t h e t a s k e a s ie r b y in c r e a s in g t h e p r o b a b ilit y o f s h o r t t im e la g e x e m p la r s . W e d id n 't
d o t h is fo r L S T M .
T r a i n i n g / T e s t i n g . W e u s e a lo c a l in p u t / o u t p u t r e p r e s e n t a t io n ( 7 in p u t u n it s , 7 o u t p u t
u n it s ) . F o llo w in g F a h lm a n , w e u s e 2 5 6 t r a in in g s t r in g s a n d 2 5 6 s e p a r a t e t e s t s t r in g s . T h e t r a in in g
s e t is g e n e r a t e d r a n d o m ly ; t r a in in g e x e m p la r s a r e p ic k e d r a n d o m ly fr o m t h e t r a in in g s e t . T e s t
s e q u e n c e s a r e g e n e r a t e d r a n d o m ly , t o o , b u t s e q u e n c e s a lr e a d y u s e d in t h e t r a in in g s e t a r e n o t
u s e d fo r t e s t in g . A ft e r s t r in g p r e s e n t a t io n , a ll a c t iv a t io n s a r e r e in it ia liz e d w it h z e r o s . A t r ia l is
c o n s id e r e d s u c c e s s fu l if a ll s t r in g s y m b o ls o f a ll s e q u e n c e s in b o t h t e s t s e t a n d t r a in in g s e t a r e
p r e d ic t e d c o r r e c t ly | t h a t is , if t h e o u t p u t u n it ( s ) c o r r e s p o n d in g t o t h e p o s s ib le n e x t s y m b o l( s )
is ( a r e ) a lw a y s t h e m o s t a c t iv e o n e s .
A r c h i t e c t u r e s . A r c h it e c t u r e s fo r R T R L , E L M , R C C a r e r e p o r t e d in t h e r e fe r e n c e s lis t e d
a b o v e . F o r L S T M , w e u s e 3 ( 4 ) m e m o r y c e ll b lo c k s . E a c h b lo c k h a s 2 ( 1 ) m e m o r y c e lls . T h e
o u t p u t la y e r 's o n ly in c o m in g c o n n e c t io n s o r ig in a t e a t m e m o r y c e lls . E a c h m e m o r y c e ll a n d e a c h
g a t e u n it r e c e iv e s in c o m in g c o n n e c t io n s fr o m a ll m e m o r y c e lls a n d g a t e u n it s ( t h e h id d e n la y e r is
fu lly c o n n e c t e d | le s s c o n n e c t iv it y m a y w o r k a s w e ll) . T h e in p u t la y e r h a s fo r w a r d c o n n e c t io n s
t o a ll u n it s in t h e h id d e n la y e r . T h e g a t e u n it s a r e b ia s e d . T h e s e a r c h it e c t u r e p a r a m e t e r s m a k e it
e a s y t o s t o r e a t le a s t 3 in p u t s ig n a ls ( a r c h it e c t u r e s 3 - 2 a n d 4 - 1 a r e e m p lo y e d t o o b t a in c o m p a r a b le
n u m b e r s o f w e ig h t s fo r b o t h a r c h it e c t u r e s : 2 6 4 fo r 4 - 1 a n d 2 7 6 fo r 3 - 2 ) . O t h e r p a r a m e t e r s m a y b e
a p p r o p r ia t e a s w e ll, h o w e v e r . A ll s ig m o id fu n c t io n s a r e lo g is t ic w it h o u t p u t r a n g e [0 ; 1 ], e x c e p t fo r
h , w h o s e r a n g e is [(cid:0) 1 ; 1 ], a n d g , w h o s e r a n g e is [(cid:0) 2 ; 2 ]. A ll w e ig h t s a r e in it ia liz e d in [(cid:0) 0 :2 ; 0 :2 ],
e x c e p t fo r t h e o u t p u t g a t e b ia s e s , w h ic h a r e in it ia liz e d t o - 1 , - 2 , a n d - 3 , r e s p e c t iv e ly ( s e e a b u s e
p r o b le m , s o lu t io n ( 2 ) o f S e c t io n 4 ) . W e t r ie d le a r n in g r a t e s o f 0 .1 , 0 .2 a n d 0 .5 .
R e s u l t s . W e u s e 3 d i(cid:11) e r e n t , r a n d o m ly g e n e r a t e d p a ir s o f t r a in in g a n d t e s t s e t s . W it h e a c h
s u c h p a ir w e r u n 1 0 t r ia ls w it h d i(cid:11) e r e n t in it ia l w e ig h t s . S e e T a b le 1 fo r r e s u lt s ( m e a n o f 3 0
t r ia ls ) . U n lik e t h e o t h e r m e t h o d s , L S T M a lw a y s le a r n s t o s o lv e t h e t a s k . E v e n w h e n w e ig n o r e
t h e u n s u c c e s s fu l t r ia ls o f t h e o t h e r a p p r o a c h e s , L S T M le a r n s m u c h fa s t e r .
I m p o r t a n c e o f o u t p u t g a t e s . T h e e x p e r im e n t p r o v id e s a n ic e e x a m p le w h e r e t h e o u t p u t g a t e
is t r u ly b e n e (cid:12) c ia l. L e a r n in g t o s t o r e t h e (cid:12) r s t T o r P s h o u ld n o t p e r t u r b a c t iv a t io n s r e p r e s e n t in g
t h e m o r e e a s ily le a r n a b le t r a n s it io n s o f t h e o r ig in a l R e b e r g r a m m a r . T h is is t h e jo b o f t h e o u t p u t
g a t e s . W it h o u t o u t p u t g a t e s , w e d id n o t a c h ie v e fa s t le a r n in g .
5 . 2 E X P E R I M E N T 2 : N O I S E - F R E E A N D N O I S Y S E Q U E N C E S
T a s k 2 a : n o i s e - f r e e s e q u e n c e s w i t h l o n g t i m e l a g s . T h e r e a r e p + 1 p o s s ib le in p u t s y m b o ls
d e n o t e d a ; :::; a ; a = x ; a = y . a is \ lo c a lly " r e p r e s e n t e d b y t h e p + 1 - d im e n s io n a l v e c t o r 1 p (cid:0) 1 p p + 1 i
w h o s e i - t h c o m p o n e n t is 1 ( a ll o t h e r c o m p o n e n t s a r e 0 ) . A n e t w it h p + 1 in p u t u n it s a n d p + 1
o u t p u t u n it s s e q u e n t ia lly o b s e r v e s in p u t s y m b o l s e q u e n c e s , o n e a t a t im e , p e r m a n e n t ly t r y in g
t o p r e d ic t t h e n e x t s y m b o l | e r r o r s ig n a ls o c c u r a t e v e r y s in g le t im e s t e p . T o e m p h a s iz e t h e
\ lo n g t im e la g p r o b le m " , w e u s e a t r a in in g s e t c o n s is t in g o f o n ly t w o v e r y s im ila r s e q u e n c e s :
( y ; a ; a ; : : : ; a ; y ) a n d ( x ; a ; a ; : : : ; a ; x ) . E a c h is s e le c t e d w it h p r o b a b ilit y 0 .5 . T o p r e d ic t 1 2 p (cid:0) 1 1 2 p (cid:0) 1
t h e (cid:12) n a l e le m e n t , t h e n e t h a s t o le a r n t o s t o r e a r e p r e s e n t a t io n o f t h e (cid:12) r s t e le m e n t fo r p t im e
s t e p s .
W e c o m p a r e \ R e a l- T im e R e c u r r e n t L e a r n in g " fo r fu lly r e c u r r e n t n e t s ( R T R L ) , \ B a c k - P r o p a -
g a t io n T h r o u g h T im e " ( B P T T ) , t h e s o m e t im e s v e r y s u c c e s s fu l 2 - n e t \ N e u r a l S e q u e n c e C h u n k e r "
( C H , S c h m id h u b e r 1 9 9 2 b ) , a n d o u r n e w m e t h o d ( L S T M ) . I n a ll c a s e s , w e ig h t s a r e in it ia liz e d in
[- 0 .2 ,0 .2 ]. D u e t o lim it e d c o m p u t a t io n t im e , t r a in in g is s t o p p e d a ft e r 5 m illio n s e q u e n c e p r e s e n -
1 2

m e t h o d h id d e n u n it s # w e ig h t s le a r n in g r a t e % o f s u c c e s s s u c c e s s a ft e r
R T R L 3 (cid:25) 1 7 0 0 .0 5 \ s o m e fr a c t io n " 1 7 3 ,0 0 0
R T R L 1 2 (cid:25) 4 9 4 0 .1 \ s o m e fr a c t io n " 2 5 ,0 0 0
|     | E   | L M   | 1          | 5        |          | (cid:25) 4 3 5 |      |     | 0     | > 2 0 0 ,0 0 0 |
| --- | --- | ----- | ---------- | -------- | -------- | -------------- | ---- | --- | ----- | -------------- |
|     | R   | C C   | 7 -        | 9        | (cid:25) | 1 1 9 - 1 9    | 8    |     | 5 0   | 1 8 2 ,0 0 0   |
|     | L S | T M 4 | b lo c k s | , s iz e | 1        | 2 6 4          | 0 .1 |     | 1 0 0 | 3 9 ,7 4 0     |
|     | L S | T M 3 | b lo c k s | , s iz e | 2        | 2 7 6          | 0 .1 |     | 1 0 0 | 2 1 ,7 3 0     |
|     | L S | T M 3 | b lo c k s | , s iz e | 2        | 2 7 6          | 0 .2 |     | 9 7   | 1 4 ,0 6 0     |
|     | L S | T M 4 | b lo c k s | , s iz e | 1        | 2 6 4          | 0 .5 |     | 9 7   | 9 ,5 0 0       |
|     | L S | T M 3 | b lo c k s | , s iz e | 2        | 2 7 6          | 0 .5 |     | 1 0 0 | 8 ,4 4 0       |
T a b le 1 : E X P E R I M E N T 1 : E m b e d d e d R e b e r g r a m m a r : p e r c e n t a g e o f s u c c e s s fu l t r ia ls a n d n u m b e r
o f s e q u e n c e p r e s e n t a t io n s u n t il s u c c e s s fo r R T R L ( r e s u lt s t a k e n fr o m S m it h a n d Z ip s e r 1 9 8 9 ) ,
\ E lm a n n e t t r a in e d b y E lm a n 's p r o c e d u r e " ( r e s u lt s t a k e n fr o m C le e r e m a n s e t a l. 1 9 8 9 ) , \ R e c u r r e n t
C a s c a d e - C o r r e la t io n " ( r e s u lt s t a k e n fr o m F a h lm a n 1 9 9 1 ) a n d o u r n e w a p p r o a c h ( L S T M ) . W e ig h t
n u m b e r s in t h e (cid:12) r s t 4 r o w s a r e e s t im a t e s | t h e c o r r e s p o n d in g p a p e r s d o n o t p r o v id e a ll t h e t e c h n ic a l
d e t a ils . O n ly L S T M a lm o s t a lw a y s le a r n s t o s o lv e t h e t a s k ( o n ly t w o fa ilu r e s o u t o f 1 5 0 t r ia ls ) .
E v e n w h e n w e ig n o r e t h e u n s u c c e s s fu l t r ia ls o f t h e o t h e r a p p r o a c h e s , L S T M le a r n s m u c h fa s t e r
( t h e n u m b e r o f r e q u ir e d t r a in in g e x a m p le s in t h e b o t t o m r o w v a r ie s b e t w e e n 3 ,8 0 0 a n d 2 4 ,1 0 0 ) .
t a t io n s . A s u c c e s s fu l r u n is o n e t h a t fu l(cid:12) lls t h e fo llo w in g c r it e r io n : a ft e r t r a in in g , d u r in g 1 0 ,0 0 0
s u c c e s s iv e , r a n d o m ly c h o s e n in p u t s e q u e n c e s , t h e m a x im a l a b s o lu t e e r r o r o f a ll o u t p u t u n it s is
| a lw | a y s b | e lo w 0 :2 | 5 . |     |     |     |     |     |     |     |
| ---- | ------- | ----------- | --- | --- | --- | --- | --- | --- | --- | --- |
A r c h i t e c t u r e s . R T R L : o n e s e lf- r e c u r r e n t h id d e n u n it , p + 1 n o n - r e c u r r e n t o u t p u t u n it s . E a c h
la y e r h a s c o n n e c t io n s fr o m a ll la y e r s b e lo w . A ll u n it s u s e t h e lo g is t ic a c t iv a t io n fu n c t io n s ig m o id
in [0 ,1 ].
|     | B P T | T : s a m e | a r c h it | e c t u r e | a s t h | e o n e t | r a in e d b y R T R | L . |     |     |
| --- | ----- | ----------- | ---------- | ----------- | ------- | --------- | -------------------- | --- | --- | --- |
C H : b o t h n e t a r c h it e c t u r e s lik e R T R L 's , b u t o n e h a s a n a d d it io n a l o u t p u t fo r p r e d ic t in g t h e
| h id | d e n | u n it o f t h | e o t h e | r o n e | ( s e e S | c h m id h | u b e r 1 9 9 2 b fo | r d e t a ils | ) . |     |
| ---- | ----- | -------------- | --------- | ------- | --------- | ---------- | -------------------- | ------------- | --- | --- |
L S T M : lik e w it h R T R L , b u t t h e h id d e n u n it is r e p la c e d b y a m e m o r y c e ll a n d a n in p u t g a t e
( n o o u t p u t g a t e r e q u ir e d ) . g is t h e lo g is t ic s ig m o id , a n d h is t h e id e n t it y fu n c t io n h : h ( x ) = x ; 8 x .
M e m o r y c e ll a n d in p u t g a t e a r e a d d e d o n c e t h e e r r o r h a s s t o p p e d d e c r e a s in g ( s e e a b u s e p r o b le m :
| s o | lu t io n | ( 1 ) in S e | c t io n | 4 ) . |     |     |     |     |     |     |
| --- | --------- | ------------ | -------- | ----- | --- | --- | --- | --- | --- | --- |
7
R e s u l t s . U s in g R T R L a n d a s h o r t 4 t im e s t e p d e la y ( p = 4 ) , o f a ll t r ia ls w e r e s u c c e s s fu l.
9
N o t r ia l w a s s u c c e s s fu l w it h p = 1 0 . W it h lo n g t im e la g s , o n ly t h e n e u r a l s e q u e n c e c h u n k e r
a n d L S T M a c h ie v e d s u c c e s s fu l t r ia ls , w h ile B P T T a n d R T R L fa ile d . W it h p = 1 0 0 , t h e 2 - n e t
s e q u e n c e c h u n k e r s o lv e d t h e t a s k in o n ly 1 o f a ll t r ia ls . L S T M , h o w e v e r , a lw a y s le a r n e d t o s o lv e
3
t h e t a s k . C o m p a r in g s u c c e s s fu l t r ia ls o n ly , L S T M le a r n e d m u c h fa s t e r . S e e T a b le 2 fo r d e t a ils . I t
s h o u ld b e m e n t io n e d , h o w e v e r , t h a t a h ie r a r c h ic a l c h u n k e r c a n a ls o a lw a y s q u ic k ly s o lv e t h is t a s k
| ( S | c h m id | h u b e r 1 9 | 9 2 c , 1 | 9 9 3 ) . |     |     |     |     |     |     |
| --- | -------- | ------------- | --------- | --------- | --- | --- | --- | --- | --- | --- |
T a s k 2 b : n o l o c a l r e g u l a r i t i e s . W it h t h e t a s k a b o v e , t h e c h u n k e r s o m e t im e s le a r n s t o
c o r r e c t ly p r e d ic t t h e (cid:12) n a l e le m e n t , b u t o n ly b e c a u s e o f p r e d ic t a b le lo c a l r e g u la r it ie s in t h e in p u t
s t r e a m t h a t a llo w fo r c o m p r e s s in g t h e s e q u e n c e . I n a n a d d it io n a l, m o r e d i(cid:14) c u lt t a s k ( in v o lv in g
m a n y m o r e d i(cid:11) e r e n t p o s s ib le s e q u e n c e s ) , w e r e m o v e c o m p r e s s ib ilit y b y r e p la c in g t h e d e t e r m in -
is t ic s u b s e q u e n c e ( a ; a ; : : : ; a ) b y a r a n d o m s u b s e q u e n c e ( o f le n g t h p (cid:0) 1 ) o v e r t h e a lp h a -
|     |     |     | 1   | 2   | p (cid:0) 1 |     |     |     |     |     |
| --- | --- | --- | --- | --- | ----------- | --- | --- | --- | --- | --- |
b e t a 1 ; a 2 ; : : : ; a p (cid:0) 1 . W e o b t a in 2 c la s s e s ( t w o s e t s o f s e q u e n c e s ) f ( y ; a i 1 ; a i 2 ; : : : ; a i p (cid:0) 1 ; y ) j 1 (cid:20)
i ; i ; : : : ; i (cid:20) p (cid:0) 1 g a n d f ( x ; a ; a ; : : : ; a ; x ) j 1 (cid:20) i ; i ; : : : ; i (cid:20) p (cid:0) 1 g . A g a in , e v e r y
| 1   | 2   | p (cid:0) 1 |     |     | i   | 1 i 2 | i p (cid:0) 1 | 1   | 2 p (cid:0) 1 |     |
| --- | --- | ----------- | --- | --- | --- | ----- | ------------- | --- | ------------- | --- |
n e x t s e q u e n c e e le m e n t h a s t o b e p r e d ic t e d . T h e o n ly t o t a lly p r e d ic t a b le t a r g e t s , h o w e v e r , a r e x
a n d y , w h ic h o c c u r a t s e q u e n c e e n d s . T r a in in g e x e m p la r s a r e c h o s e n r a n d o m ly fr o m t h e 2 c la s s e s .
A r c h it e c t u r e s a n d p a r a m e t e r s a r e t h e s a m e a s in E x p e r im e n t 2 a . A s u c c e s s fu l r u n is o n e t h a t
fu l(cid:12) lls t h e fo llo w in g c r it e r io n : a ft e r t r a in in g , d u r in g 1 0 ,0 0 0 s u c c e s s iv e , r a n d o m ly c h o s e n in p u t
|     |     |     |     |     |     |     | 1 3 |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

M e t h o d D e la y p L e a r n in g r a t e # w e ig h t s % S u c c e s s fu l t r ia ls S u c c e s s a ft e r
|     | R T R L | 4     | 1 .0          | 3 6       |     | 7 8   | 1 ,0 4 3 ,0 0 0   |
| --- | ------- | ----- | ------------- | --------- | --- | ----- | ----------------- |
|     | R T R L | 4     | 4 .0          | 3 6       |     | 5 6   | 8 9 2 ,0 0 0      |
|     | R T R L | 4     | 1 0 .0        | 3 6       |     | 2 2   | 2 5 4 ,0 0 0      |
|     | R T R L | 1 0   | 1 .0 - 1 0 .0 | 1 4 4     |     | 0     | > 5 ,0 0 0 ,0 0 0 |
|     | R T R L | 1 0 0 | 1 .0 - 1 0 .0 | 1 0 4 0 4 |     | 0     | > 5 ,0 0 0 ,0 0 0 |
|     | B P T T | 1 0 0 | 1 .0 - 1 0 .0 | 1 0 4 0 4 |     | 0     | > 5 ,0 0 0 ,0 0 0 |
|     | C H     | 1 0 0 | 1 .0          | 1 0 5 0 6 |     | 3 3   | 3 2 ,4 0 0        |
|     | L S T M | 1 0 0 | 1 .0          | 1 0 5 0 4 |     | 1 0 0 | 5 ,0 4 0          |
T a b le 2 : T a s k 2 a : P e r c e n t a g e o f s u c c e s s fu l t r ia ls a n d n u m b e r o f t r a in in g s e q u e n c e s u n t il s u c c e s s ,
fo r \ R e a l- T im e R e c u r r e n t L e a r n in g " ( R T R L ) , \ B a c k - P r o p a g a t io n T h r o u g h T im e " ( B P T T ) , n e u r a l
s e q u e n c e c h u n k in g ( C H ) , a n d t h e n e w m e t h o d ( L S T M ) . T a b le e n t r ie s r e fe r t o m e a n s o f 1 8 t r ia ls .
W it h 1 0 0 t im e s t e p d e la y s , o n ly C H a n d L S T M a c h ie v e s u c c e s s fu l t r ia ls . E v e n w h e n w e ig n o r e t h e
| u n s | u c c e s s fu l t r ia | ls o f t h e o t | h e r a p p r o a c h e s | , L S T M le a r | n s m u c | h fa s t e r . |     |
| ----- | ----------------------- | ---------------- | ------------------------- | ---------------- | --------- | -------------- | --- |
s e q u e n c e s , t h e m a x im a l a b s o lu t e e r r o r o f a ll o u t p u t u n it s is b e lo w 0 :2 5 a t s e q u e n c e e n d .
R e s u l t s . A s e x p e c t e d , t h e c h u n k e r fa ile d t o s o lv e t h is t a s k ( s o d id B P T T a n d R T R L , o f
c o u r s e ) . L S T M , h o w e v e r , w a s a lw a y s s u c c e s s fu l. O n a v e r a g e ( m e a n o f 1 8 t r ia ls ) , s u c c e s s fo r
p = 1 0 0 w a s a c h ie v e d a ft e r 5 ,6 8 0 s e q u e n c e p r e s e n t a t io n s . T h is d e m o n s t r a t e s t h a t L S T M d o e s n o t
| r e q | u ir e s e q u e n c | e r e g u la r it ie | s t o w o r k w e ll. |     |     |     |     |
| ----- | -------------------- | -------------------- | --------------------- | --- | --- | --- | --- |
T a s k 2 c : v e r y l o n g t i m e l a g s | n o l o c a l r e g u l a r i t i e s . T h is is t h e m o s t d i(cid:14) c u lt t a s k in
t h is s u b s e c t io n . T o o u r k n o w le d g e n o o t h e r r e c u r r e n t n e t a lg o r it h m c a n s o lv e it . N o w t h e r e a r e p + 4
p o s s ib le in p u t s y m b o ls d e n o t e d a 1 ; :::; a p (cid:0) 1 ; a p ; a p + 1 = e ; a p + 2 = b ; a p + 3 = x ; a p + 4 = y . a 1 ; :::; a p
a r e a ls o c a lle d \ d is t r a c t o r s y m b o ls " . A g a in , a i is lo c a lly r e p r e s e n t e d b y t h e p + 4 - d im e n s io n a l v e c t o r
w h o s e i t h c o m p o n e n t is 1 ( a ll o t h e r c o m p o n e n t s a r e 0 ) . A n e t w it h p + 4 in p u t u n it s a n d 2 o u t p u t
u n it s s e q u e n t ia lly o b s e r v e s in p u t s y m b o l s e q u e n c e s , o n e a t a t im e . T r a in in g s e q u e n c e s a r e r a n d o m ly
c h o s e n fr o m t h e u n io n o f t w o v e r y s im ila r s u b s e t s o f s e q u e n c e s : f ( b ; y ; a i 1 ; a i 2 ; : : : ; a i q + k ; e ; y ) j 1 (cid:20)
i 1 ; i 2 ; : : : ; i q + k (cid:20) q g a n d f ( b ; x ; a i ; a i ; : : : ; a i ; e ; x ) j 1 (cid:20) i 1 ; i 2 ; : : : ; i q + k (cid:20) q g . T o p r o d u c e a
|     |     |     | 1 2 | q + k |     |     |     |
| --- | --- | --- | --- | ----- | --- | --- | --- |
t r a in in g s e q u e n c e , w e ( 1 ) r a n d o m ly g e n e r a t e a s e q u e n c e p r e (cid:12) x o f le n g t h q + 2 , ( 2 ) r a n d o m ly
9
g e n e r a t e a s e q u e n c e s u (cid:14) x o f a d d it io n a l e le m e n t s ( 6= b ; e ; x ; y ) w it h p r o b a b ilit y o r , a lt e r n a t iv e ly ,
1 0
a n e w it h p r o b a b ilit y 1 . I n t h e la t t e r c a s e , w e ( 3 ) c o n c lu d e t h e s e q u e n c e w it h x o r y , d e p e n d in g
1 0
o n t h e s e c o n d e le m e n t . F o r a g iv e n k , t h is le a d s t o a u n ifo r m d is t r ib u t io n o n t h e p o s s ib le s e q u e n c e s
w it h le n g t h q + k + 4 . T h e m in im a l s e q u e n c e le n g t h is q + 4 ; t h e e x p e c t e d le n g t h is
1
X
|     |     |     | 1   | 9 k         |         |       |     |
| --- | --- | --- | --- | ----------- | ------- | ----- | --- |
|     |     |     | 4 + | ( ) ( q + k | ) = q + | 1 4 : |     |
|     |     |     | 1 0 | 1 0         |         |       |     |
k = 0
q + 1 0 q
T h e e x p e c t e d n u m b e r o f o c c u r r e n c e s o f e le m e n t a i ; 1 (cid:20) i (cid:20) p , in a s e q u e n c e is p (cid:25) p . T h e
g o a l is t o p r e d ic t t h e la s t s y m b o l, w h ic h a lw a y s o c c u r s a ft e r t h e \ t r ig g e r s y m b o l" e . E r r o r s ig n a ls
a r e g e n e r a t e d o n ly a t s e q u e n c e e n d s . T o p r e d ic t t h e (cid:12) n a l e le m e n t , t h e n e t h a s t o le a r n t o s t o r e a
r e p r e s e n t a t io n o f t h e s e c o n d e le m e n t fo r a t le a s t q + 1 t im e s t e p s ( u n t il it s e e s t h e t r ig g e r s y m b o l
e ) . S u c c e s s is d e (cid:12) n e d a s \ p r e d ic t io n e r r o r ( fo r (cid:12) n a l s e q u e n c e e le m e n t ) o f b o t h o u t p u t u n it s a lw a y s
| b e lo | w 0 :2 , fo r 1 | 0 ,0 0 0 s u c c e s | s iv e , r a n d o m ly | c h o s e n in p u | t s e q u | e n c e s " . |     |
| ------ | --------------- | -------------------- | ----------------------- | ------------------ | --------- | ------------- | --- |
A r c h i t e c t u r e / L e a r n i n g . T h e n e t h a s p + 4 in p u t u n it s a n d 2 o u t p u t u n it s . W e ig h t s a r e
in it ia liz e d in [- 0 .2 ,0 .2 ]. T o a v o id t o o m u c h le a r n in g t im e v a r ia n c e d u e t o d i(cid:11) e r e n t w e ig h t in it ia l-
iz a t io n s , t h e h id d e n la y e r g e t s t w o m e m o r y c e lls ( t w o c e ll b lo c k s o f s iz e 1 | a lt h o u g h o n e w o u ld
b e s u (cid:14) c ie n t ) . T h e r e a r e n o o t h e r h id d e n u n it s . T h e o u t p u t la y e r r e c e iv e s c o n n e c t io n s o n ly fr o m
m e m o r y c e lls . M e m o r y c e lls a n d g a t e u n it s r e c e iv e c o n n e c t io n s fr o m in p u t u n it s , m e m o r y c e lls
a n d g a t e u n it s ( i.e ., t h e h id d e n la y e r is fu lly c o n n e c t e d ) . N o b ia s w e ig h t s a r e u s e d . h a n d g a r e
lo g is t ic s ig m o id s w it h o u t p u t r a n g e s [(cid:0) 1 ; 1 ] a n d [(cid:0) 2 ; 2 ], r e s p e c t iv e ly . T h e le a r n in g r a t e is 0 .0 1 .
1 4

q
|     | q ( t im | e la g (cid:0) 1 ) | p ( # r a n d o m | in p u t s ) | p # w e ig h | t s S u c c e s s | a ft e r |
| --- | -------- | ------------------ | ----------------- | ------------ | ------------ | ----------------- | -------- |
|     |          | 5 0                | 5 0               |              | 1 3 6 4      | 3 0 ,0            | 0 0      |
|     | 1        | 0 0                | 1 0 0             |              | 1 6 6 4      | 3 1 ,0            | 0 0      |
|     | 2        | 0 0                | 2 0 0             |              | 1 1 2 6 4    | 3 3 ,0            | 0 0      |
|     | 5        | 0 0                | 5 0 0             |              | 1 3 0 6 4    | 3 8 ,0            | 0 0      |
|     | 1        | ,0 0 0             | 1 ,0 0 0          |              | 1 6 0 6 4    | 4 9 ,0            | 0 0      |
|     | 1        | ,0 0 0             | 5 0 0             |              | 2 3 0 6 4    | 4 9 ,0            | 0 0      |
|     | 1        | ,0 0 0             | 2 0 0             |              | 5 1 2 6 4    | 7 5 ,0            | 0 0      |
|     | 1        | ,0 0 0             | 1 0 0             | 1            | 0 6 6 4      | 1 3 5 ,0          | 0 0      |
|     | 1        | ,0 0 0             | 5 0               | 2            | 0 3 6 4      | 2 0 3 ,0          | 0 0      |
T a b le 3 : T a s k 2 c : L S T M w it h v e r y lo n g m in im a l t im e la g s q + 1 a n d a lo t o f n o is e . p is t h e
q
n u m b e r o f a v a ila b le d is t r a c t o r s y m b o ls ( p + 4 is t h e n u m b e r o f in p u t u n it s ) . is t h e e x p e c t e d
p
n u m b e r o f o c c u r r e n c e s o f a g iv e n d is t r a c t o r s y m b o l in a s e q u e n c e . T h e r ig h t m o s t c o lu m n lis t s t h e
n u m b e r o f t r a in in g s e q u e n c e s r e q u ir e d b y L S T M ( B P T T , R T R L a n d t h e o t h e r c o m p e t it o r s h a v e
n o c h a n c e o f s o lv in g t h is t a s k ) . I f w e le t t h e n u m b e r o f d is t r a c t o r s y m b o ls ( a n d w e ig h t s ) in c r e a s e
in p r o p o r t io n t o t h e t im e la g , le a r n in g t im e in c r e a s e s v e r y s lo w ly . T h e lo w e r b lo c k illu s t r a t e s t h e
| e x p e c t e d | s lo w - d o w n | d u e t o in c r | e a s e d fr e q u e n | c y o f d is t r a | c t o r s y m b o ls . |     |     |
| --------------- | ---------------- | ---------------- | ---------------------- | ------------------ | ---------------------- | --- | --- |
N o t e t h a t t h e m in im a l t im e la g is q + 1 | t h e n e t n e v e r s e e s s h o r t t r a in in g s e q u e n c e s fa c ilit a t in g
| t h e c la s | s i(cid:12) c a t io n o | f lo n g t e s t s | e q u e n c e s . |     |     |     |     |
| ------------ | ------------------------ | ------------------ | ----------------- | --- | --- | --- | --- |
R e s u l t s . 2 0 t r ia ls w e r e m a d e fo r a ll t e s t e d p a ir s ( p ; q ) . T a b le 3 lis t s t h e m e a n o f t h e n u m b e r
o f t r a in in g s e q u e n c e s r e q u ir e d b y L S T M t o a c h ie v e s u c c e s s ( B P T T a n d R T R L h a v e n o c h a n c e o f
| s o lv in g | n o n - t r iv ia l | t a s k s w it h m | in im a l t im e | la g s o f 1 0 0 | 0 s t e p s ) . |     |     |
| ----------- | ------------------- | ------------------ | ---------------- | ---------------- | --------------- | --- | --- |
S c a l i n g . T a b le 3 s h o w s t h a t if w e le t t h e n u m b e r o f in p u t s y m b o ls ( a n d w e ig h t s ) in c r e a s e
in p r o p o r t io n t o t h e t im e la g , le a r n in g t im e in c r e a s e s v e r y s lo w ly . T h is is a a n o t h e r r e m a r k a b le
p r o p e r t y o f L S T M n o t s h a r e d b y a n y o t h e r m e t h o d w e a r e a w a r e o f. I n d e e d , R T R L a n d B P T T
a r e fa r fr o m s c a lin g r e a s o n a b ly | in s t e a d , t h e y a p p e a r t o s c a le e x p o n e n t ia lly , a n d a p p e a r q u it e
| u s e le s s | w h e n t h e t im | e la g s e x c | e e d a s fe w a s | 1 0 s t e p s . |     |     |     |
| ------------ | ------------------ | -------------- | ------------------ | --------------- | --- | --- | --- |
q
D i s t r a c t o r i n (cid:13) u e n c e . I n T a b le 3 , t h e c o lu m n h e a d e d b y g iv e s t h e e x p e c t e d fr e q u e n c y o f
p
d is t r a c t o r s y m b o ls . I n c r e a s in g t h is fr e q u e n c y d e c r e a s e s le a r n in g s p e e d , a n e (cid:11) e c t d u e t o w e ig h t
| o s c illa t | io n s c a u s e d | b y fr e q u e n t | ly o b s e r v e d in | p u t s y m b o | ls . |     |     |
| ------------ | ------------------ | ------------------ | --------------------- | --------------- | ---- | --- | --- |
5 . 3 E X P E R I M E N T 3 : N O I S E A N D S I G N A L O N S A M E C H A N N E L
T h is e x p e r im e n t s e r v e s t o illu s t r a t e t h a t L S T M d o e s n o t e n c o u n t e r fu n d a m e n t a l p r o b le m s if n o is e
a n d s ig n a l a r e m ix e d o n t h e s a m e in p u t lin e . W e in it ia lly fo c u s o n B e n g io e t a l.'s s im p le 1 9 9 4
\ 2 - s e q u e n c e p r o b le m " ; in E x p e r im e n t 3 c w e w ill t h e n p o s e a m o r e c h a lle n g in g 2 - s e q u e n c e p r o b le m .
T a s k 3 a ( \ 2 - s e q u e n c e p r o b le m " ) . T h e t a s k is t o o b s e r v e a n d t h e n c la s s ify in p u t s e q u e n c e s .
T h e r e a r e t w o c la s s e s , e a c h o c c u r r in g w it h p r o b a b ilit y 0 .5 . T h e r e is o n ly o n e in p u t lin e . O n ly
t h e (cid:12) r s t N r e a l- v a lu e d s e q u e n c e e le m e n t s c o n v e y r e le v a n t in fo r m a t io n a b o u t t h e c la s s . S e q u e n c e
e le m e n t s a t p o s it io n s t > N a r e g e n e r a t e d b y a G a u s s ia n w it h m e a n z e r o a n d v a r ia n c e 0 .2 . C a s e
N = 1 : t h e (cid:12) r s t s e q u e n c e e le m e n t is 1 .0 fo r c la s s 1 , a n d - 1 .0 fo r c la s s 2 . C a s e N = 3 : t h e (cid:12) r s t
t h r e e e le m e n t s a r e 1 .0 fo r c la s s 1 a n d - 1 .0 fo r c la s s 2 . T h e t a r g e t a t t h e s e q u e n c e e n d is 1 .0 fo r
c la s s 1 a n d 0 .0 fo r c la s s 2 . C o r r e c t c la s s i(cid:12) c a t io n is d e (cid:12) n e d a s \ a b s o lu t e o u t p u t e r r o r a t s e q u e n c e
e n d b e lo w 0 .2 " . G iv e n a c o n s t a n t T , t h e s e q u e n c e le n g t h is r a n d o m ly s e le c t e d b e t w e e n T a n d T +
T / 1 0 ( a d i(cid:11) e r e n c e t o B e n g io e t a l.'s p r o b le m is t h a t t h e y a ls o p e r m it s h o r t e r s e q u e n c e s o f le n g t h
T / 2 ) .
G u e s s i n g . B e n g io e t a l. ( 1 9 9 4 ) a n d B e n g io a n d F r a s c o n i ( 1 9 9 4 ) t e s t e d 7 d i(cid:11) e r e n t m e t h o d s
o n t h e 2 - s e q u e n c e p r o b le m . W e d is c o v e r e d , h o w e v e r , t h a t r a n d o m w e ig h t g u e s s in g e a s ily o u t p e r -
1 5

T N s t o p : S T 1 s t o p : S T 2 # w e ig h t s S T 2 : fr a c t io n m is c la s s i(cid:12) e d
1 0 0 3 2 7 ,3 8 0 3 9 ,8 5 0 1 0 2 0 .0 0 0 1 9 5
1 0 0 1 5 8 ,3 7 0 6 4 ,3 3 0 1 0 2 0 .0 0 0 1 1 7
1 0 0 0 3 4 4 6 ,8 5 0 4 5 2 ,4 6 0 1 0 2 0 .0 0 0 0 7 8
T a b le 4 : T a s k 3 a : B e n g io e t a l.'s 2 - s e q u e n c e p r o b le m . T is m in im a l s e q u e n c e le n g t h . N is t h e
n u m b e r o f in fo r m a t io n - c o n v e y in g e le m e n t s a t s e q u e n c e b e g in . T h e c o lu m n h e a d e d b y S T 1 ( S T 2 )
g iv e s t h e n u m b e r o f s e q u e n c e p r e s e n t a t io n s r e q u ir e d t o a c h ie v e s t o p p in g c r it e r io n S T 1 ( S T 2 ) . T h e
r ig h t m o s t c o lu m n lis t s t h e fr a c t io n o f m is c la s s i(cid:12) e d p o s t - t r a in in g s e q u e n c e s ( w it h a b s o lu t e e r r o r >
0 .2 ) fr o m a t e s t s e t c o n s is t in g o f 2 5 6 0 s e q u e n c e s ( t e s t e d a ft e r S T 2 w a s a c h ie v e d ) . A ll v a lu e s a r e
m e a n s o f 1 0 t r ia ls . W e d is c o v e r e d , h o w e v e r , t h a t t h is p r o b le m is s o s im p le t h a t r a n d o m w e ig h t
g u e s s in g s o lv e s it fa s t e r t h a n L S T M a n d a n y o t h e r m e t h o d fo r w h ic h t h e r e a r e p u b lis h e d r e s u lt s .
5
fo r m s t h e m a ll, b e c a u s e t h e p r o b le m is s o s im p le . S e e S c h m id h u b e r a n d H o c h r e it e r ( 1 9 9 6 ) a n d
H o c h r e it e r a n d S c h m id h u b e r ( 1 9 9 6 , 1 9 9 7 ) fo r a d d it io n a l r e s u lt s in t h is v e in .
L S T M a r c h i t e c t u r e . W e u s e a 3 - la y e r n e t w it h 1 in p u t u n it , 1 o u t p u t u n it , a n d 3 c e ll b lo c k s
o f s iz e 1 . T h e o u t p u t la y e r r e c e iv e s c o n n e c t io n s o n ly fr o m m e m o r y c e lls . M e m o r y c e lls a n d g a t e
u n it s r e c e iv e in p u t s fr o m in p u t u n it s , m e m o r y c e lls a n d g a t e u n it s , a n d h a v e b ia s w e ig h t s . G a t e
u n it s a n d o u t p u t u n it a r e lo g is t ic s ig m o id in [0 ; 1 ], h in [(cid:0) 1 ; 1 ], a n d g in [(cid:0) 2 ; 2 ].
T r a i n i n g / T e s t i n g . A ll w e ig h t s ( e x c e p t t h e b ia s w e ig h t s t o g a t e u n it s ) a r e r a n d o m ly in it ia liz e d
in t h e r a n g e [(cid:0) 0 :1 ; 0 :1 ]. T h e (cid:12) r s t in p u t g a t e b ia s is in it ia liz e d w it h (cid:0) 1 :0 , t h e s e c o n d w it h (cid:0) 3 :0 ,
a n d t h e t h ir d w it h (cid:0) 5 :0 . T h e (cid:12) r s t o u t p u t g a t e b ia s is in it ia liz e d w it h (cid:0) 2 :0 , t h e s e c o n d w it h (cid:0) 4 :0
a n d t h e t h ir d w it h (cid:0) 6 :0 . T h e p r e c is e in it ia liz a t io n v a lu e s h a r d ly m a t t e r t h o u g h , a s c o n (cid:12) r m e d b y
a d d it io n a l e x p e r im e n t s . T h e le a r n in g r a t e is 1 .0 . A ll a c t iv a t io n s a r e r e s e t t o z e r o a t t h e b e g in n in g
o f a n e w s e q u e n c e .
W e s t o p t r a in in g ( a n d ju d g e t h e t a s k a s b e in g s o lv e d ) a c c o r d in g t o t h e fo llo w in g c r it e r ia : S T 1 :
n o n e o f 2 5 6 s e q u e n c e s fr o m a r a n d o m ly c h o s e n t e s t s e t is m is c la s s i(cid:12) e d . S T 2 : S T 1 is s a t is (cid:12) e d , a n d
m e a n a b s o lu t e t e s t s e t e r r o r is b e lo w 0 .0 1 . I n c a s e o f S T 2 , a n a d d it io n a l t e s t s e t c o n s is t in g o f 2 5 6 0
r a n d o m ly c h o s e n s e q u e n c e s is u s e d t o d e t e r m in e t h e fr a c t io n o f m is c la s s i(cid:12) e d s e q u e n c e s .
R e s u l t s . S e e T a b le 4 . T h e r e s u lt s a r e m e a n s o f 1 0 t r ia ls w it h d i(cid:11) e r e n t w e ig h t in it ia liz a t io n s
in t h e r a n g e [(cid:0) 0 :1 ; 0 :1 ]. L S T M is a b le t o s o lv e t h is p r o b le m , t h o u g h b y fa r n o t a s fa s t a s r a n d o m
w e ig h t g u e s s in g ( s e e p a r a g r a p h \ G u e s s in g " a b o v e ) . C le a r ly , t h is t r iv ia l p r o b le m d o e s n o t p r o v id e a
v e r y g o o d t e s t b e d t o c o m p a r e p e r fo r m a n c e o f v a r io u s n o n - t r iv ia l a lg o r it h m s . S t ill, it d e m o n s t r a t e s
t h a t L S T M d o e s n o t e n c o u n t e r fu n d a m e n t a l p r o b le m s w h e n fa c e d w it h s ig n a l a n d n o is e o n t h e
s a m e c h a n n e l.
T a s k 3 b . A r c h it e c t u r e , p a r a m e t e r s , e t c . lik e in T a s k 3 a , b u t n o w w it h G a u s s ia n n o is e ( m e a n
0 a n d v a r ia n c e 0 .2 ) a d d e d t o t h e in fo r m a t io n - c o n v e y in g e le m e n t s ( t < = N ) . W e s t o p t r a in in g
( a n d ju d g e t h e t a s k a s b e in g s o lv e d ) a c c o r d in g t o t h e fo llo w in g , s lig h t ly r e d e (cid:12) n e d c r it e r ia : S T 1 :
le s s t h a n 6 o u t o f 2 5 6 s e q u e n c e s fr o m a r a n d o m ly c h o s e n t e s t s e t a r e m is c la s s i(cid:12) e d . S T 2 : S T 1 is
s a t is (cid:12) e d , a n d m e a n a b s o lu t e t e s t s e t e r r o r is b e lo w 0 .0 4 . I n c a s e o f S T 2 , a n a d d it io n a l t e s t s e t
c o n s is t in g o f 2 5 6 0 r a n d o m ly c h o s e n s e q u e n c e s is u s e d t o d e t e r m in e t h e fr a c t io n o f m is c la s s i(cid:12) e d
s e q u e n c e s .
R e s u l t s . S e e T a b le 5 . T h e r e s u lt s r e p r e s e n t m e a n s o f 1 0 t r ia ls w it h d i(cid:11) e r e n t w e ig h t in it ia liz a -
t io n s . L S T M e a s ily s o lv e s t h e p r o b le m .
T a s k 3 c . A r c h it e c t u r e , p a r a m e t e r s , e t c . lik e in T a s k 3 a , b u t w it h a fe w e s s e n t ia l c h a n g e s t h a t
m a k e t h e t a s k n o n - t r iv ia l: t h e t a r g e t s a r e 0 .2 a n d 0 .8 fo r c la s s 1 a n d c la s s 2 , r e s p e c t iv e ly , a n d
t h e r e is G a u s s ia n n o is e o n t h e t a r g e t s ( m e a n 0 a n d v a r ia n c e 0 .1 ; s t .d e v . 0 .3 2 ) . T o m in im iz e m e a n
s q u a r e d e r r o r , t h e s y s t e m h a s t o le a r n t h e c o n d it io n a l e x p e c t a t io n s o f t h e t a r g e t s g iv e n t h e in p u t s .
M is c la s s i(cid:12) c a t io n is d e (cid:12) n e d a s \ a b s o lu t e d i(cid:11) e r e n c e b e t w e e n o u t p u t a n d n o is e - fr e e t a r g e t ( 0 .2 fo r
5 It s h o u ld b e m e n t io n e d , h o w e v e r , t h a t d i(cid:11) e r e n t in p u t r e p r e s e n t a t io n s a n d d i(cid:11) e r e n t ty p e s o f n o is e m a y le a d t o
w o r s e g u e s s in g p e r fo r m a n c e ( Y o s h u a B e n g io , p e r s o n a l c o m m u n ic a t io n , 1 9 9 6 ) .
1 6

|     | T       | N s t o p : S | T 1 s t o p : S T | 2 # w e ig h | t s S T 2 : | fr a c t io n m is c la | s s i(cid:12) e d |
| --- | ------- | ------------- | ----------------- | ------------ | ----------- | ----------------------- | ----------------- |
|     | 1 0 0   | 3 4 1 ,7 4    | 0 4 3 ,2 5 0      | 1 0 2        |             | 0 .0 0 8 2 8            |                   |
|     | 1 0 0   | 1 7 4 ,9 5    | 0 7 8 ,4 3 0      | 1 0 2        |             | 0 .0 1 5 0 0            |                   |
|     | 1 0 0 0 | 1 4 8 1 ,0    | 6 0 4 8 5 ,0 8 0  | 1 0 2        |             | 0 .0 1 2 0 7            |                   |
T a b le 5 : T a s k 3 b : m o d i(cid:12) e d 2 - s e q u e n c e p r o b le m . S a m e a s in T a b le 4 , b u t n o w t h e in fo r m a t io n -
| c o n v | e y in g e le m e | n t s a r e a ls o p | e r t u r b e d b y n o | is e . |     |     |     |
| ------- | ----------------- | -------------------- | ----------------------- | ------ | --- | --- | --- |
T N s t o p # w e ig h t s fr a c t io n m is c la s s i(cid:12) e d a v . d i(cid:11) e r e n c e t o m e a n
|     | 1 0 0 3 | 2 6 9 ,6 5 0 | 1 0 2 | 0 .0 0 5 5 8 |     | 0 .0 1 4 |     |
| --- | ------- | ------------ | ----- | ------------ | --- | -------- | --- |
|     | 1 0 0 1 | 5 6 5 ,6 4 0 | 1 0 2 | 0 .0 0 4 4 1 |     | 0 .0 1 2 |     |
T a b le 6 : T a s k 3 c : m o d i(cid:12) e d , m o r e c h a lle n g in g 2 - s e q u e n c e p r o b le m . S a m e a s in T a b le 4 , b u t w it h
n o is y r e a l- v a lu e d t a r g e t s . T h e s y s t e m h a s t o le a r n t h e c o n d it io n a l e x p e c t a t io n s o f t h e t a r g e t s g iv e n
t h e in p u t s . T h e r ig h t m o s t c o lu m n p r o v id e s t h e a v e r a g e d i(cid:11) e r e n c e b e t w e e n n e t w o r k o u t p u t a n d
e x p e c t e d t a r g e t . U n lik e 3 a a n d 3 b , t h is t a s k c a n n o t b e s o lv e d q u ic k ly b y r a n d o m w e ig h t g u e s s in g .
c la s s 1 a n d 0 .8 fo r c la s s 2 ) > 0 .1 . " T h e n e t w o r k o u t p u t is c o n s id e r e d a c c e p t a b le if t h e m e a n
a b s o lu t e d i(cid:11) e r e n c e b e t w e e n n o is e - fr e e t a r g e t a n d o u t p u t is b e lo w 0 .0 1 5 . S in c e t h is r e q u ir e s h ig h
w e ig h t p r e c is io n , T a s k 3 c ( u n lik e 3 a a n d 3 b ) c a n n o t b e s o lv e d q u ic k ly b y r a n d o m g u e s s in g .
T r a i n i n g / T e s t i n g . T h e le a r n in g r a t e is 0 :1 . W e s t o p t r a in in g a c c o r d in g t o t h e fo llo w in g
c r it e r io n : n o n e o f 2 5 6 s e q u e n c e s fr o m a r a n d o m ly c h o s e n t e s t s e t is m is c la s s i(cid:12) e d , a n d m e a n
a b s o lu t e d i(cid:11) e r e n c e b e t w e e n n o is e fr e e t a r g e t a n d o u t p u t is b e lo w 0 .0 1 5 . A n a d d it io n a l t e s t s e t
c o n s is t in g o f 2 5 6 0 r a n d o m ly c h o s e n s e q u e n c e s is u s e d t o d e t e r m in e t h e fr a c t io n o f m is c la s s i(cid:12) e d
| s e q u | e n c e s . |     |     |     |     |     |     |
| ------- | ----------- | --- | --- | --- | --- | --- | --- |
R e s u l t s . S e e T a b le 6 . T h e r e s u lt s r e p r e s e n t m e a n s o f 1 0 t r ia ls w it h d i(cid:11) e r e n t w e ig h t in it ia l-
iz a t io n s . D e s p it e t h e n o is y t a r g e t s , L S T M s t ill c a n s o lv e t h e p r o b le m b y le a r n in g t h e e x p e c t e d
| t a r g e | t v a lu e s . |           |               |           |       |     |     |
| --------- | -------------- | --------- | ------------- | --------- | ----- | --- | --- |
| 5 . 4     | E X P E R      | I M E N T | 4 : A D D I N | G P R O B | L E M |     |     |
T h e d i(cid:14) c u lt t a s k in t h is s e c t io n is o f a t y p e t h a t h a s n e v e r b e e n s o lv e d b y o t h e r r e c u r r e n t n e t a l-
g o r it h m s . I t s h o w s t h a t L S T M c a n s o lv e lo n g t im e la g p r o b le m s in v o lv in g d is t r ib u t e d , c o n t in u o u s -
| v a lu e | d r e p r e s e n t | a t io n s . |     |     |     |     |     |
| -------- | ------------------- | ------------ | --- | --- | --- | --- | --- |
T a s k . E a c h e le m e n t o f e a c h in p u t s e q u e n c e is a p a ir o f c o m p o n e n t s . T h e (cid:12) r s t c o m p o n e n t
is a r e a l v a lu e r a n d o m ly c h o s e n fr o m t h e in t e r v a l [(cid:0) 1 ; 1 ]; t h e s e c o n d is e it h e r 1 .0 , 0 .0 , o r - 1 .0 ,
a n d is u s e d a s a m a r k e r : a t t h e e n d o f e a c h s e q u e n c e , t h e t a s k is t o o u t p u t t h e s u m o f t h e (cid:12) r s t
c o m p o n e n t s o f t h o s e p a ir s t h a t a r e m a r k e d b y s e c o n d c o m p o n e n t s e q u a l t o 1 .0 . S e q u e n c e s h a v e
T
r a n d o m le n g t h s b e t w e e n t h e m in im a l s e q u e n c e le n g t h T a n d T + 1 0 . I n a g iv e n s e q u e n c e e x a c t ly
t w o p a ir s a r e m a r k e d a s fo llo w s : w e (cid:12) r s t r a n d o m ly s e le c t a n d m a r k o n e o f t h e (cid:12) r s t t e n p a ir s
T
( w h o s e (cid:12) r s t c o m p o n e n t w e c a ll X 1 ) . T h e n w e r a n d o m ly s e le c t a n d m a r k o n e o f t h e (cid:12) r s t 2 (cid:0) 1
s t ill u n m a r k e d p a ir s ( w h o s e (cid:12) r s t c o m p o n e n t w e c a ll X 2 ) . T h e s e c o n d c o m p o n e n t s o f a ll r e m a in in g
p a ir s a r e z e r o e x c e p t fo r t h e (cid:12) r s t a n d (cid:12) n a l p a ir , w h o s e s e c o n d c o m p o n e n t s a r e - 1 . ( I n t h e r a r e c a s e
w h e r e t h e (cid:12) r s t p a ir o f t h e s e q u e n c e g e t s m a r k e d , w e s e t X 1 t o z e r o .) A n e r r o r s ig n a l is g e n e r a t e d
X 1 + X 2
o n ly a t t h e s e q u e n c e e n d : t h e t a r g e t is 0 :5 + ( t h e s u m X 1 + X 2 s c a le d t o t h e in t e r v a l [0 ; 1 ]) .
4 :0
A s e q u e n c e is p r o c e s s e d c o r r e c t ly if t h e a b s o lu t e e r r o r a t t h e s e q u e n c e e n d is b e lo w 0 .0 4 .
A r c h i t e c t u r e . W e u s e a 3 - la y e r n e t w it h 2 in p u t u n it s , 1 o u t p u t u n it , a n d 2 c e ll b lo c k s o f s iz e
2 . T h e o u t p u t la y e r r e c e iv e s c o n n e c t io n s o n ly fr o m m e m o r y c e lls . M e m o r y c e lls a n d g a t e u n it s
r e c e iv e in p u t s fr o m m e m o r y c e lls a n d g a t e u n it s ( i.e ., t h e h id d e n la y e r is fu lly c o n n e c t e d | le s s
c o n n e c t iv it y m a y w o r k a s w e ll) . T h e in p u t la y e r h a s fo r w a r d c o n n e c t io n s t o a ll u n it s in t h e h id d e n
1 7

T m in im a l la g # w e ig h t s # w r o n g p r e d ic t io n s S u c c e s s a ft e r
1 0 0 5 0 9 3 1 o u t o f 2 5 6 0 7 4 ,0 0 0
5 0 0 2 5 0 9 3 0 o u t o f 2 5 6 0 2 0 9 ,0 0 0
1 0 0 0 5 0 0 9 3 1 o u t o f 2 5 6 0 8 5 3 ,0 0 0
T a b le 7 : E X P E R I M E N T 4 : R e s u lt s fo r t h e A d d in g P r o b le m . T is t h e m in im a l s e q u e n c e le n g t h ,
T = 2 t h e m in im a l t im e la g . \ # w r o n g p r e d ic t io n s " is t h e n u m b e r o f in c o r r e c t ly p r o c e s s e d s e q u e n c e s
( e r r o r > 0 .0 4 ) fr o m a t e s t s e t c o n t a in in g 2 5 6 0 s e q u e n c e s . T h e r ig h t m o s t c o lu m n g iv e s t h e n u m b e r
o f t r a in in g s e q u e n c e s r e q u ir e d t o a c h ie v e t h e s t o p p in g c r it e r io n . A ll v a lu e s a r e m e a n s o f 1 0 t r ia ls .
F o r T = 1 0 0 0 t h e n u m b e r o f r e q u ir e d t r a in in g e x a m p le s v a r ie s b e t w e e n 3 7 0 ,0 0 0 a n d 2 ,0 2 0 ,0 0 0 ,
e x c e e d in g 7 0 0 ,0 0 0 in o n ly 3 c a s e s .
la y e r . A ll n o n - in p u t u n it s h a v e b ia s w e ig h t s . T h e s e a r c h it e c t u r e p a r a m e t e r s m a k e it e a s y t o s t o r e
a t le a s t 2 in p u t s ig n a ls ( a c e ll b lo c k s iz e o f 1 w o r k s w e ll, t o o ) . A ll a c t iv a t io n fu n c t io n s a r e lo g is t ic
w it h o u t p u t r a n g e [0 ; 1 ], e x c e p t fo r h , w h o s e r a n g e is [(cid:0) 1 ; 1 ], a n d g , w h o s e r a n g e is [(cid:0) 2 ; 2 ].
S t a t e d r i f t v e r s u s i n i t i a l b i a s . N o t e t h a t t h e t a s k r e q u ir e s s t o r in g t h e p r e c is e v a lu e s o f
r e a l n u m b e r s fo r lo n g d u r a t io n s | t h e s y s t e m m u s t le a r n t o p r o t e c t m e m o r y c e ll c o n t e n t s a g a in s t
e v e n m in o r in t e r n a l s t a t e d r ift ( s e e S e c t io n 4 ) . T o s t u d y t h e s ig n i(cid:12) c a n c e o f t h e d r ift p r o b le m ,
w e m a k e t h e t a s k e v e n m o r e d i(cid:14) c u lt b y b ia s in g a ll n o n - in p u t u n it s , t h u s a r t i(cid:12) c ia lly in d u c in g
in t e r n a l s t a t e d r ift . A ll w e ig h t s ( in c lu d in g t h e b ia s w e ig h t s ) a r e r a n d o m ly in it ia liz e d in t h e r a n g e
[(cid:0) 0 :1 ; 0 :1 ]. F o llo w in g S e c t io n 4 's r e m e d y fo r s t a t e d r ift s , t h e (cid:12) r s t in p u t g a t e b ia s is in it ia liz e d w it h
(cid:0) 3 :0 , t h e s e c o n d w it h (cid:0) 6 :0 ( t h o u g h t h e p r e c is e v a lu e s h a r d ly m a t t e r , a s c o n (cid:12) r m e d b y a d d it io n a l
e x p e r im e n t s ) .
T r a i n i n g / T e s t i n g . T h e le a r n in g r a t e is 0 .5 . T r a in in g is s t o p p e d o n c e t h e a v e r a g e t r a in in g
e r r o r is b e lo w 0 .0 1 , a n d t h e 2 0 0 0 m o s t r e c e n t s e q u e n c e s w e r e p r o c e s s e d c o r r e c t ly .
R e s u l t s . W it h a t e s t s e t c o n s is t in g o f 2 5 6 0 r a n d o m ly c h o s e n s e q u e n c e s , t h e a v e r a g e t e s t s e t
e r r o r w a s a lw a y s b e lo w 0 .0 1 , a n d t h e r e w e r e n e v e r m o r e t h a n 3 in c o r r e c t ly p r o c e s s e d s e q u e n c e s .
T a b le 7 s h o w s d e t a ils .
T h e e x p e r im e n t d e m o n s t r a t e s : ( 1 ) L S T M is a b le t o w o r k w e ll w it h d is t r ib u t e d r e p r e s e n t a t io n s .
( 2 ) L S T M is a b le t o le a r n t o p e r fo r m c a lc u la t io n s in v o lv in g c o n t in u o u s v a lu e s . ( 3 ) S in c e t h e s y s t e m
T
m a n a g e s t o s t o r e c o n t in u o u s v a lu e s w it h o u t d e t e r io r a t io n fo r m in im a l d e la y s o f t im e s t e p s , t h e r e
2
is n o s ig n i(cid:12) c a n t , h a r m fu l in t e r n a l s t a t e d r ift .
5 . 5 E X P E R I M E N T 5 : M U L T I P L I C A T I O N P R O B L E M
O n e m a y a r g u e t h a t L S T M is a b it b ia s e d t o w a r d s t a s k s s u c h a s t h e A d d in g P r o b le m fr o m t h e
p r e v io u s s u b s e c t io n . S o lu t io n s t o t h e A d d in g P r o b le m m a y e x p lo it t h e C E C 's b u ilt - in in t e g r a t io n
c a p a b ilit ie s . A lt h o u g h t h is C E C p r o p e r t y m a y b e v ie w e d a s a fe a t u r e r a t h e r t h a n a d is a d v a n t a g e
( in t e g r a t io n s e e m s t o b e a n a t u r a l s u b t a s k o f m a n y t a s k s o c c u r r in g in t h e r e a l w o r ld ) , t h e q u e s t io n
a r is e s w h e t h e r L S T M c a n a ls o s o lv e t a s k s w it h in h e r e n t ly n o n - in t e g r a t iv e s o lu t io n s . T o t e s t t h is ,
w e c h a n g e t h e p r o b le m b y r e q u ir in g t h e (cid:12) n a l t a r g e t t o e q u a l t h e p r o d u c t ( in s t e a d o f t h e s u m ) o f
e a r lie r m a r k e d in p u t s .
T a s k . L ik e t h e t a s k in S e c t io n 5 .4 , e x c e p t t h a t t h e (cid:12) r s t c o m p o n e n t o f e a c h p a ir is a r e a l v a lu e
r a n d o m ly c h o s e n fr o m t h e in t e r v a l [0 ; 1 ]. I n t h e r a r e c a s e w h e r e t h e (cid:12) r s t p a ir o f t h e in p u t s e q u e n c e
g e t s m a r k e d , w e s e t X t o 1 .0 . T h e t a r g e t a t s e q u e n c e e n d is t h e p r o d u c t X (cid:2) X . 1 1 2
A r c h i t e c t u r e . L ik e in S e c t io n 5 .4 . A ll w e ig h t s ( in c lu d in g t h e b ia s w e ig h t s ) a r e r a n d o m ly
in it ia liz e d in t h e r a n g e [(cid:0) 0 :1 ; 0 :1 ].
T r a i n i n g / T e s t i n g . T h e le a r n in g r a t e is 0 .1 . W e t e s t p e r fo r m a n c e t w ic e : a s s o o n a s le s s
t h a n n o f t h e 2 0 0 0 m o s t r e c e n t t r a in in g s e q u e n c e s le a d t o a b s o lu t e e r r o r s e x c e e d in g 0 .0 4 , w h e r e s e q
n = 1 4 0 , a n d n = 1 3 . W h y t h e s e v a lu e s ? n = 1 4 0 is s u (cid:14) c ie n t t o le a r n s t o r a g e o f t h e s e q s e q s e q
r e le v a n t in p u t s . I t is n o t e n o u g h t h o u g h t o (cid:12) n e - t u n e t h e p r e c is e (cid:12) n a l o u t p u t s . n = 1 3 , h o w e v e r , s e q
1 8

T m in im a l la g # w e ig h t s n # w r o n g p r e d ic t io n s M S E S u c c e s s a ft e r s e q
1 0 0 5 0 9 3 1 4 0 1 3 9 o u t o f 2 5 6 0 0 .0 2 2 3 4 8 2 ,0 0 0
1 0 0 5 0 9 3 1 3 1 4 o u t o f 2 5 6 0 0 .0 1 3 9 1 ,2 7 3 ,0 0 0
T a b le 8 : E X P E R I M E N T 5 : R e s u lt s fo r t h e M u lt ip lic a t io n P r o b le m . T is t h e m in im a l s e q u e n c e
le n g t h , T = 2 t h e m in im a l t im e la g . W e t e s t o n a t e s t s e t c o n t a in in g 2 5 6 0 s e q u e n c e s a s s o o n a s le s s
t h a n n o f t h e 2 0 0 0 m o s t r e c e n t t r a in in g s e q u e n c e s le a d t o e r r o r > 0 .0 4 . \ # w r o n g p r e d ic t io n s " s e q
is t h e n u m b e r o f t e s t s e q u e n c e s w it h e r r o r > 0 .0 4 . M S E is t h e m e a n s q u a r e d e r r o r o n t h e t e s t
s e t . T h e r ig h t m o s t c o lu m n lis t s n u m b e r s o f t r a in in g s e q u e n c e s r e q u ir e d t o a c h ie v e t h e s t o p p in g
c r it e r io n . A ll v a lu e s a r e m e a n s o f 1 0 t r ia ls .
le a d s t o q u it e s a t is fa c t o r y r e s u lt s .
R e s u l t s . F o r n = 1 4 0 ( n = 1 3 ) w it h a t e s t s e t c o n s is t in g o f 2 5 6 0 r a n d o m ly c h o s e n s e q s e q
s e q u e n c e s , t h e a v e r a g e t e s t s e t e r r o r w a s a lw a y s b e lo w 0 .0 2 6 ( 0 .0 1 3 ) , a n d t h e r e w e r e n e v e r m o r e
t h a n 1 7 0 ( 1 5 ) in c o r r e c t ly p r o c e s s e d s e q u e n c e s . T a b le 8 s h o w s d e t a ils . ( A n e t w it h a d d it io n a l
s t a n d a r d h id d e n u n it s o r w it h a h id d e n la y e r a b o v e t h e m e m o r y c e lls m a y le a r n t h e (cid:12) n e - t u n in g
p a r t m o r e q u ic k ly .)
T h e e x p e r im e n t d e m o n s t r a t e s : L S T M c a n s o lv e t a s k s in v o lv in g b o t h c o n t in u o u s - v a lu e d r e p r e -
s e n t a t io n s a n d n o n - in t e g r a t iv e in fo r m a t io n p r o c e s s in g .
5 . 6 E X P E R I M E N T 6 : T E M P O R A L O R D E R
I n t h is s u b s e c t io n , L S T M s o lv e s o t h e r d i(cid:14) c u lt ( b u t a r t i(cid:12) c ia l) t a s k s t h a t h a v e n e v e r b e e n s o lv e d b y
p r e v io u s r e c u r r e n t n e t a lg o r it h m s . T h e e x p e r im e n t s h o w s t h a t L S T M is a b le t o e x t r a c t in fo r m a t io n
c o n v e y e d b y t h e t e m p o r a l o r d e r o f w id e ly s e p a r a t e d in p u t s .
T a s k 6 a : t w o r e l e v a n t , w i d e l y s e p a r a t e d s y m b o l s . T h e g o a l is t o c la s s ify s e q u e n c e s .
E le m e n t s a n d t a r g e t s a r e r e p r e s e n t e d lo c a lly ( in p u t v e c t o r s w it h o n ly o n e n o n - z e r o b it ) . T h e
s e q u e n c e s t a r t s w it h a n E , e n d s w it h a B ( t h e \ t r ig g e r s y m b o l" ) a n d o t h e r w is e c o n s is t s o f r a n d o m ly
c h o s e n s y m b o ls fr o m t h e s e t f a ; b ; c ; d g e x c e p t fo r t w o e le m e n t s a t p o s it io n s t a n d t t h a t a r e e it h e r 1 2
X o r Y . T h e s e q u e n c e le n g t h is r a n d o m ly c h o s e n b e t w e e n 1 0 0 a n d 1 1 0 , t is r a n d o m ly c h o s e n 1
b e t w e e n 1 0 a n d 2 0 , a n d t is r a n d o m ly c h o s e n b e t w e e n 5 0 a n d 6 0 . T h e r e a r e 4 s e q u e n c e c la s s e s 2
Q ; R ; S ; U w h ic h d e p e n d o n t h e t e m p o r a l o r d e r o f X a n d Y . T h e r u le s a r e : X ; X ! Q ; X ; Y !
R ; Y ; X ! S ; Y ; Y ! U .
T a s k 6 b : t h r e e r e l e v a n t , w i d e l y s e p a r a t e d s y m b o l s . A g a in , t h e g o a l is t o c la s s ify
s e q u e n c e s . E le m e n t s / t a r g e t s a r e r e p r e s e n t e d lo c a lly . T h e s e q u e n c e s t a r t s w it h a n E , e n d s w it h
a B ( t h e \ t r ig g e r s y m b o l" ) , a n d o t h e r w is e c o n s is t s o f r a n d o m ly c h o s e n s y m b o ls fr o m t h e s e t
f a ; b ; c ; d g e x c e p t fo r t h r e e e le m e n t s a t p o s it io n s t ; t a n d t t h a t a r e e it h e r X o r Y . T h e s e q u e n c e 1 2 3
le n g t h is r a n d o m ly c h o s e n b e t w e e n 1 0 0 a n d 1 1 0 , t is r a n d o m ly c h o s e n b e t w e e n 1 0 a n d 2 0 , t is 1 2
r a n d o m ly c h o s e n b e t w e e n 3 3 a n d 4 3 , a n d t is r a n d o m ly c h o s e n b e t w e e n 6 6 a n d 7 6 . T h e r e a r e 8 3
s e q u e n c e c la s s e s Q ; R ; S ; U ; V ; A ; B ; C w h ic h d e p e n d o n t h e t e m p o r a l o r d e r o f t h e X s a n d Y s . T h e
r u le s a r e : X ; X ; X ! Q ; X ; X ; Y ! R ; X ; Y ; X ! S ; X ; Y ; Y ! U ; Y ; X ; X ! V ; Y ; X ; Y !
A ; Y ; Y ; X ! B ; Y ; Y ; Y ! C .
T h e r e a r e a s m a n y o u t p u t u n it s a s t h e r e a r e c la s s e s . E a c h c la s s is lo c a lly r e p r e s e n t e d b y a
b in a r y t a r g e t v e c t o r w it h o n e n o n - z e r o c o m p o n e n t . W it h b o t h t a s k s , e r r o r s ig n a ls o c c u r o n ly a t
t h e e n d o f a s e q u e n c e . T h e s e q u e n c e is c la s s i(cid:12) e d c o r r e c t ly if t h e (cid:12) n a l a b s o lu t e e r r o r o f a ll o u t p u t
u n it s is b e lo w 0 .3 .
A r c h i t e c t u r e . W e u s e a 3 - la y e r n e t w it h 8 in p u t u n it s , 2 ( 3 ) c e ll b lo c k s o f s iz e 2 a n d 4
( 8 ) o u t p u t u n it s fo r T a s k 6 a ( 6 b ) . A g a in a ll n o n - in p u t u n it s h a v e b ia s w e ig h t s , a n d t h e o u t p u t
la y e r r e c e iv e s c o n n e c t io n s fr o m m e m o r y c e lls o n ly . M e m o r y c e lls a n d g a t e u n it s r e c e iv e in p u t s
fr o m in p u t u n it s , m e m o r y c e lls a n d g a t e u n it s ( i.e ., t h e h id d e n la y e r is fu lly c o n n e c t e d | le s s
c o n n e c t iv it y m a y w o r k a s w e ll) . T h e a r c h it e c t u r e p a r a m e t e r s fo r T a s k 6 a ( 6 b ) m a k e it e a s y t o
1 9

s t o r e a t le a s t 2 ( 3 ) in p u t s ig n a ls . A ll a c t iv a t io n fu n c t io n s a r e lo g is t ic w it h o u t p u t r a n g e [0 ; 1 ],
| e x c e p | t fo r h , w | h o s e r | a n g e is | [(cid:0) 1 ; 1 ], a n d g | , w h o s e | r a n g e is | [(cid:0) 2 ; 2 ]. |     |     |     |
| --------- | ------------ | --------- | ---------- | ------------------------- | ----------- | ------------ | ----------------- | --- | --- | --- |
T r a i n i n g / T e s t i n g . T h e le a r n in g r a t e is 0 .5 ( 0 .1 ) fo r E x p e r im e n t 6 a ( 6 b ) . T r a in in g is s t o p p e d
o n c e t h e a v e r a g e t r a in in g e r r o r fa lls b e lo w 0 .1 a n d t h e 2 0 0 0 m o s t r e c e n t s e q u e n c e s w e r e c la s s i(cid:12) e d
c o r r e c t ly . A ll w e ig h t s a r e in it ia liz e d in t h e r a n g e [(cid:0) 0 :1 ; 0 :1 ]. T h e (cid:12) r s t in p u t g a t e b ia s is in it ia liz e d
w it h (cid:0) 2 :0 , t h e s e c o n d w it h (cid:0) 4 :0 , a n d ( fo r E x p e r im e n t 6 b ) t h e t h ir d w it h (cid:0) 6 :0 ( a g a in , w e c o n (cid:12) r m e d
| b y a d | d it io n a l e | x p e r im | e n t s t h | a t t h e p r e c is | e v a lu e s | h a r d ly | m a t t e r ) . |     |     |     |
| ------- | --------------- | ---------- | ----------- | -------------------- | ------------ | ---------- | --------------- | --- | --- | --- |
R e s u l t s . W it h a t e s t s e t c o n s is t in g o f 2 5 6 0 r a n d o m ly c h o s e n s e q u e n c e s , t h e a v e r a g e t e s t s e t
e r r o r w a s a lw a y s b e lo w 0 .1 , a n d t h e r e w e r e n e v e r m o r e t h a n 3 in c o r r e c t ly c la s s i(cid:12) e d s e q u e n c e s .
| T a b le | 9 s h o w s | d e t a ils | .   |     |     |     |     |     |     |     |
| -------- | ----------- | ----------- | --- | --- | --- | --- | --- | --- | --- | --- |
T h e e x p e r im e n t s h o w s t h a t L S T M is a b le t o e x t r a c t in fo r m a t io n c o n v e y e d b y t h e t e m p o r a l
o r d e r o f w id e ly s e p a r a t e d in p u t s . I n T a s k 6 a , fo r in s t a n c e , t h e d e la y s b e t w e e n (cid:12) r s t a n d s e c o n d
r e le v a n t in p u t a n d b e t w e e n s e c o n d r e le v a n t in p u t a n d s e q u e n c e e n d a r e a t le a s t 3 0 t im e s t e p s .
|     |     |     | t a s k   | # w e ig h t s | # w r o n | g p r e d ic | t io n s | S u c c e s | s a ft e r |     |
| --- | --- | --- | --------- | -------------- | --------- | ------------ | -------- | ----------- | ---------- | --- |
|     |     | T   | a s k 6 a | 1 5 6          | 1 o u     | t o f 2 5    | 6 0      | 3 1 ,3      | 9 0        |     |
|     |     | T   | a s k 6 b | 3 0 8          | 2 o u     | t o f 2 5    | 6 0      | 5 7 1       | ,1 0 0     |     |
T a b le 9 : E X P E R I M E N T 6 : R e s u lt s fo r t h e T e m p o r a l O r d e r P r o b le m . \ # w r o n g p r e d ic t io n s " is
t h e n u m b e r o f in c o r r e c t ly c la s s i(cid:12) e d s e q u e n c e s ( e r r o r > 0 .3 fo r a t le a s t o n e o u t p u t u n it ) fr o m a
t e s t s e t c o n t a in in g 2 5 6 0 s e q u e n c e s . T h e r ig h t m o s t c o lu m n g iv e s t h e n u m b e r o f t r a in in g s e q u e n c e s
r e q u ir e d t o a c h ie v e t h e s t o p p in g c r it e r io n . T h e r e s u lt s fo r T a s k 6 a a r e m e a n s o f 2 0 t r ia ls ; t h o s e
| fo r T | a s k 6 b o f | 1 0 t r ia | ls . |     |     |     |     |     |     |     |
| ------ | ------------- | ---------- | ---- | --- | --- | --- | --- | --- | --- | --- |
T y p i c a l s o l u t i o n s . I n E x p e r im e n t 6 a , h o w d o e s L S T M d is t in g u is h b e t w e e n t e m p o r a l o r d e r s
( X ; Y ) a n d ( Y ; X ) ? O n e o f m a n y p o s s ib le s o lu t io n s is t o s t o r e t h e (cid:12) r s t X o r Y in c e ll b lo c k 1 , a n d
t h e s e c o n d X = Y in c e ll b lo c k 2 . B e fo r e t h e (cid:12) r s t X = Y o c c u r s , b lo c k 1 c a n s e e t h a t it is s t ill e m p t y
b y m e a n s o f it s r e c u r r e n t c o n n e c t io n s . A ft e r t h e (cid:12) r s t X = Y , b lo c k 1 c a n c lo s e it s in p u t g a t e . O n c e
b lo c k 1 is (cid:12) lle d a n d c lo s e d , t h is fa c t w ill b e c o m e v is ib le t o b lo c k 2 ( r e c a ll t h a t a ll g a t e u n it s a n d
| a ll m | e m o r y c e lls | r e c e | iv e c o n n | e c t io n s fr o m | a ll n o n - | o u t p u t | u n it s ) . |     |     |     |
| ------ | ----------------- | ------- | ------------ | ------------------- | ------------ | ----------- | ------------ | --- | --- | --- |
T y p ic a l s o lu t io n s , h o w e v e r , r e q u ir e o n ly o n e m e m o r y c e ll b lo c k . T h e b lo c k s t o r e s t h e (cid:12) r s t X
o r Y ; o n c e t h e s e c o n d X = Y o c c u r s , it c h a n g e s it s s t a t e d e p e n d in g o n t h e (cid:12) r s t s t o r e d s y m b o l.
S o lu t io n t y p e 1 e x p lo it s t h e c o n n e c t io n b e t w e e n m e m o r y c e ll o u t p u t a n d in p u t g a t e u n it | t h e
fo llo w in g e v e n t s c a u s e d i(cid:11) e r e n t in p u t g a t e a c t iv a t io n s : \ X o c c u r s in c o n ju n c t io n w it h a (cid:12) lle d
b lo c k " ; \ X o c c u r s in c o n ju n c t io n w it h a n e m p t y b lo c k " . S o lu t io n t y p e 2 is b a s e d o n a s t r o n g
p o s it iv e c o n n e c t io n b e t w e e n m e m o r y c e ll o u t p u t a n d m e m o r y c e ll in p u t . T h e p r e v io u s o c c u r r e n c e
o f X ( Y ) is r e p r e s e n t e d b y a p o s it iv e ( n e g a t iv e ) in t e r n a l s t a t e . O n c e t h e in p u t g a t e o p e n s fo r t h e
s e c o n d t im e , s o d o e s t h e o u t p u t g a t e , a n d t h e m e m o r y c e ll o u t p u t is fe d b a c k t o it s o w n in p u t .
T h is c a u s e s ( X ; Y ) t o b e r e p r e s e n t e d b y a p o s it iv e in t e r n a l s t a t e , b e c a u s e X c o n t r ib u t e s t o t h e
n e w in t e r n a l s t a t e t w ic e ( v ia c u r r e n t in t e r n a l s t a t e a n d c e ll o u t p u t fe e d b a c k ) . S im ila r ly , ( Y ; X )
| g e t s | r e p r e s e n t e | d b y a | n e g a t iv | e in t e r n a l s t a | t e . |     |     |     |     |     |
| ------- | ------------------- | ------- | ------------ | ---------------------- | ----- | --- | --- | --- | --- | --- |
5 . 7 S U M M A R Y O F E X P E R I M E N T A L C O N D I T I O N S
T h e t w o t a b le s in t h is s u b s e c t io n p r o v id e a n o v e r v ie w o f t h e m o s t im p o r t a n t L S T M p a r a m e t e r s
a n d a r c h it e c t u r a l d e t a ils fo r E x p e r im e n t s 1 { 6 . T h e c o n d it io n s o f t h e s im p le e x p e r im e n t s 2 a a n d
2 b d i(cid:11) e r s lig h t ly fr o m t h o s e o f t h e o t h e r , m o r e s y s t e m a t ic e x p e r im e n t s , d u e t o h is t o r ic a l r e a s o n s .
|     | 1   | 2 3 | 4   | 5 6 7 | 8 9 | 1   | 0 1 | 1 1 | 2 1 3 | 1 4 1 5 |
| --- | --- | --- | --- | ----- | --- | --- | --- | --- | ----- | ------- |
T a s k p la g b s in o u t w c o g b ig b b ia s h g (cid:11)
1 - 1 9 9 4 1 7 7 2 6 4 F - 1 ,- 2 ,- 3 ,- 4 r g a h 1 g 2 0 .1
|     | 1 - 2 | 9 9 | 3   | 2 7 7 | 2 7 6 F | - 1 ,- | 2 ,- 3 | r g       | a h 1      | g 2 0 .1            |
| --- | ----- | --- | --- | ----- | ------- | ------ | ------ | --------- | ---------- | ------------------- |
|     |       |     |     |       |         |        | t o    | b e c o n | t in u e d | o n n e x t p a g e |
2 0

c o n t in u e d fr o m p r e v io u s p a g e
1 2 3 4 5 6 7 8 9 1 0 1 1 1 2 1 3 1 4 1 5
T a s k p la g b s in o u t w c o g b ig b b ia s h g (cid:11)
1 - 3 9 9 3 2 7 7 2 7 6 F - 1 ,- 2 ,- 3 r g a h 1 g 2 0 .2
1 - 4 9 9 4 1 7 7 2 6 4 F - 1 ,- 2 ,- 3 ,- 4 r g a h 1 g 2 0 .5
1 - 5 9 9 3 2 7 7 2 7 6 F - 1 ,- 2 ,- 3 r g a h 1 g 2 0 .5
2 a 1 0 0 1 0 0 1 1 1 0 1 1 0 1 1 0 5 0 4 B n o o g n o n e n o n e id g 1 1 .0
2 b 1 0 0 1 0 0 1 1 1 0 1 1 0 1 1 0 5 0 4 B n o o g n o n e n o n e id g 1 1 .0
2 c - 1 5 0 5 0 2 1 5 4 2 3 6 4 F n o n e n o n e n o n e h 1 g 2 0 .0 1
2 c - 2 1 0 0 1 0 0 2 1 1 0 4 2 6 6 4 F n o n e n o n e n o n e h 1 g 2 0 .0 1
2 c - 3 2 0 0 2 0 0 2 1 2 0 4 2 1 2 6 4 F n o n e n o n e n o n e h 1 g 2 0 .0 1
2 c - 4 5 0 0 5 0 0 2 1 5 0 4 2 3 0 6 4 F n o n e n o n e n o n e h 1 g 2 0 .0 1
2 c - 5 1 0 0 0 1 0 0 0 2 1 1 0 0 4 2 6 0 6 4 F n o n e n o n e n o n e h 1 g 2 0 .0 1
2 c - 6 1 0 0 0 1 0 0 0 2 1 5 0 4 2 3 0 6 4 F n o n e n o n e n o n e h 1 g 2 0 .0 1
2 c - 7 1 0 0 0 1 0 0 0 2 1 2 0 4 2 1 2 6 4 F n o n e n o n e n o n e h 1 g 2 0 .0 1
2 c - 8 1 0 0 0 1 0 0 0 2 1 1 0 4 2 6 6 4 F n o n e n o n e n o n e h 1 g 2 0 .0 1
2 c - 9 1 0 0 0 1 0 0 0 2 1 5 4 2 3 6 4 F n o n e n o n e n o n e h 1 g 2 0 .0 1
3 a 1 0 0 1 0 0 3 1 1 1 1 0 2 F - 2 ,- 4 ,- 6 - 1 ,- 3 ,- 5 b 1 h 1 g 2 1 .0
3 b 1 0 0 1 0 0 3 1 1 1 1 0 2 F - 2 ,- 4 ,- 6 - 1 ,- 3 ,- 5 b 1 h 1 g 2 1 .0
3 c 1 0 0 1 0 0 3 1 1 1 1 0 2 F - 2 ,- 4 ,- 6 - 1 ,- 3 ,- 5 b 1 h 1 g 2 0 .1
4 - 1 1 0 0 5 0 2 2 2 1 9 3 F r - 3 ,- 6 a ll h 1 g 2 0 .5
4 - 2 5 0 0 2 5 0 2 2 2 1 9 3 F r - 3 ,- 6 a ll h 1 g 2 0 .5
4 - 3 1 0 0 0 5 0 0 2 2 2 1 9 3 F r - 3 ,- 6 a ll h 1 g 2 0 .5
5 1 0 0 5 0 2 2 2 1 9 3 F r r a ll h 1 g 2 0 .1
6 a 1 0 0 4 0 2 2 8 4 1 5 6 F r - 2 ,- 4 a ll h 1 g 2 0 .5
6 b 1 0 0 2 4 3 2 8 8 3 0 8 F r - 2 ,- 4 ,- 6 a ll h 1 g 2 0 .1
T a b le 1 0 : S u m m a r y o f e x p e r im e n t a l c o n d it io n s fo r L S T M , P a r t I . 1 s t c o lu m n : t a s k n u m b e r . 2 n d
c o lu m n : m in im a l s e q u e n c e le n g t h p . 3 r d c o lu m n : m in im a l n u m b e r o f s t e p s b e t w e e n m o s t r e c e n t
r e le v a n t in p u t in fo r m a t io n a n d t e a c h e r s ig n a l. 4 t h c o lu m n : n u m b e r o f c e ll b lo c k s b . 5 t h c o lu m n :
b lo c k s iz e s . 6 t h c o lu m n : n u m b e r o f in p u t u n it s i n . 7 t h c o lu m n : n u m b e r o f o u t p u t u n it s o u t . 8 t h
c o lu m n : n u m b e r o f w e ig h t s w . 9 t h c o lu m n : c d e s c r ib e s c o n n e c t iv it y : \ F " m e a n s \ o u t p u t la y e r
r e c e iv e s c o n n e c t io n s fr o m m e m o r y c e lls ; m e m o r y c e lls a n d g a t e u n it s r e c e iv e c o n n e c t io n s fr o m
in p u t u n it s , m e m o r y c e lls a n d g a t e u n it s " ; \ B " m e a n s \ e a c h la y e r r e c e iv e s c o n n e c t io n s fr o m a ll
la y e r s b e lo w " . 1 0 t h c o lu m n : in it ia l o u t p u t g a t e b ia s o g b , w h e r e \ r " s t a n d s fo r \ r a n d o m ly c h o s e n
fr o m t h e in t e r v a l [(cid:0) 0 :1 ; 0 :1 ]" a n d \ n o o g " m e a n s \ n o o u t p u t g a t e u s e d " . 1 1 t h c o lu m n : in it ia l in p u t
g a t e b ia s i g b ( s e e 1 0 t h c o lu m n ) . 1 2 t h c o lu m n : w h ic h u n it s h a v e b ia s w e ig h t s ? \ b 1 " s t a n d s fo r \ a ll
h id d e n u n it s " , \ g a " fo r \ o n ly g a t e u n it s " , a n d \ a ll" fo r \ a ll n o n - in p u t u n it s " . 1 3 t h c o lu m n : t h e
fu n c t io n h , w h e r e \ id " is id e n t it y fu n c t io n , \ h 1 " is lo g is t ic s ig m o id in [(cid:0) 2 ; 2 ]. 1 4 t h c o lu m n : t h e
lo g is t ic fu n c t io n g , w h e r e \ g 1 " is s ig m o id in [0 ; 1 ], \ g 2 " in [(cid:0) 1 ; 1 ]. 1 5 t h c o lu m n : le a r n in g r a t e (cid:11) .
1 2 3 4 5 6
T a s k s e le c t in t e r v a l t e s t s e t s iz e s t o p p in g c r it e r io n s u c c e s s
1 t 1 [(cid:0) 0 :2 ; 0 :2 ] 2 5 6 t r a in in g & t e s t c o r r e c t ly p r e d . s e e t e x t
2 a t 1 [(cid:0) 0 :2 ; 0 :2 ] n o t e s t s e t a ft e r 5 m illio n e x e m p la r s A B S ( 0 .2 5 )
2 b t 2 [(cid:0) 0 :2 ; 0 :2 ] 1 0 0 0 0 a ft e r 5 m illio n e x e m p la r s A B S ( 0 .2 5 )
2 c t 2 [(cid:0) 0 :2 ; 0 :2 ] 1 0 0 0 0 a ft e r 5 m illio n e x e m p la r s A B S ( 0 .2 )
3 a t 3 [(cid:0) 0 :1 ; 0 :1 ] 2 5 6 0 S T 1 a n d S T 2 ( s e e t e x t ) A B S ( 0 .2 )
3 b t 3 [(cid:0) 0 :1 ; 0 :1 ] 2 5 6 0 S T 1 a n d S T 2 ( s e e t e x t ) A B S ( 0 .2 )
3 c t 3 [(cid:0) 0 :1 ; 0 :1 ] 2 5 6 0 S T 1 a n d S T 2 ( s e e t e x t ) s e e t e x t
4 t 3 [(cid:0) 0 :1 ; 0 :1 ] 2 5 6 0 S T 3 ( 0 .0 1 ) A B S ( 0 .0 4 )
5 t 3 [(cid:0) 0 :1 ; 0 :1 ] 2 5 6 0 s e e t e x t A B S ( 0 .0 4 )
6 a t 3 [(cid:0) 0 :1 ; 0 :1 ] 2 5 6 0 S T 3 ( 0 .1 ) A B S ( 0 .3 )
6 b t 3 [(cid:0) 0 :1 ; 0 :1 ] 2 5 6 0 S T 3 ( 0 .1 ) A B S ( 0 .3 )
2 1

T a b le 1 1 : S u m m a r y o f e x p e r im e n t a l c o n d it io n s fo r L S T M , P a r t I I . 1 s t c o lu m n : t a s k n u m b e r .
2 n d c o lu m n : t r a in in g e x e m p la r s e le c t io n , w h e r e \ t 1 " s t a n d s fo r \ r a n d o m ly c h o s e n fr o m t r a in in g
s e t " , \ t 2 " fo r \ r a n d o m ly c h o s e n fr o m 2 c la s s e s " , a n d \ t 3 " fo r \ r a n d o m ly g e n e r a t e d o n - lin e " . 3 r d
c o lu m n : w e ig h t in it ia liz a t io n in t e r v a l. 4 t h c o lu m n : t e s t s e t s iz e . 5 t h c o lu m n : s t o p p in g c r it e r io n
fo r t r a in in g , w h e r e \ S T 3 ( (cid:12) ) " s t a n d s fo r \ a v e r a g e t r a in in g e r r o r b e lo w (cid:12) a n d t h e 2 0 0 0 m o s t r e c e n t
s e q u e n c e s w e r e p r o c e s s e d c o r r e c t ly " . 6 t h c o lu m n : s u c c e s s ( c o r r e c t c la s s i(cid:12) c a t io n ) c r it e r io n , w h e r e
\ A B S ( (cid:12) ) " s t a n d s fo r \ a b s o lu t e e r r o r o f a ll o u t p u t u n it s a t s e q u e n c e e n d is b e lo w (cid:12) " .
6 D I S C U S S I O N
L i m i t a t i o n s o f L S T M .
(cid:15) T h e p a r t ic u la r ly e (cid:14) c ie n t t r u n c a t e d b a c k p r o p v e r s io n o f t h e L S T M a lg o r it h m w ill n o t e a s ily
s o lv e p r o b le m s s im ila r t o \ s t r o n g ly d e la y e d X O R p r o b le m s " , w h e r e t h e g o a l is t o c o m p u t e t h e
X O R o f t w o w id e ly s e p a r a t e d in p u t s t h a t p r e v io u s ly o c c u r r e d s o m e w h e r e in a n o is y s e q u e n c e .
T h e r e a s o n is t h a t s t o r in g o n ly o n e o f t h e in p u t s w ill n o t h e lp t o r e d u c e t h e e x p e c t e d e r r o r
| t h e t a s k is n o n - d e c o m p o s a b le in t h e s e n s e t h a t it is im p o s s ib le t o in c r e m e n t a lly r e d u c e
t h e e r r o r b y (cid:12) r s t s o lv in g a n e a s ie r s u b g o a l.
I n t h e o r y , t h is lim it a t io n c a n b e c ir c u m v e n t e d b y u s in g t h e fu ll g r a d ie n t ( p e r h a p s w it h a d -
d it io n a l c o n v e n t io n a l h id d e n u n it s r e c e iv in g in p u t fr o m t h e m e m o r y c e lls ) . B u t w e d o n o t
r e c o m m e n d c o m p u t in g t h e fu ll g r a d ie n t fo r t h e fo llo w in g r e a s o n s : ( 1 ) I t in c r e a s e s c o m p u t a -
t io n a l c o m p le x it y . ( 2 ) C o n s t a n t e r r o r (cid:13) o w t h r o u g h C E C s c a n b e s h o w n o n ly fo r t r u n c a t e d
L S T M . ( 3 ) W e a c t u a lly d id c o n d u c t a fe w e x p e r im e n t s w it h n o n - t r u n c a t e d L S T M . T h e r e
w a s n o s ig n i(cid:12) c a n t d i(cid:11) e r e n c e t o t r u n c a t e d L S T M , e x a c t ly b e c a u s e o u t s id e t h e C E C s e r r o r
(cid:13) o w t e n d s t o v a n is h q u ic k ly . F o r t h e s a m e r e a s o n fu ll B P T T d o e s n o t o u t p e r fo r m t r u n c a t e d
B P T T .
(cid:15) E a c h m e m o r y c e ll b lo c k n e e d s t w o a d d it io n a l u n it s ( in p u t a n d o u t p u t g a t e ) . I n c o m p a r is o n
t o s t a n d a r d r e c u r r e n t n e t s , h o w e v e r , t h is d o e s n o t in c r e a s e t h e n u m b e r o f w e ig h t s b y m o r e
t h a n a fa c t o r o f 9 : e a c h c o n v e n t io n a l h id d e n u n it is r e p la c e d b y a t m o s t 3 u n it s in t h e
2
L S T M a r c h it e c t u r e , in c r e a s in g t h e n u m b e r o f w e ig h t s b y a fa c t o r o f 3 in t h e fu lly c o n n e c t e d
c a s e . N o t e , h o w e v e r , t h a t o u r e x p e r im e n t s u s e q u it e c o m p a r a b le w e ig h t n u m b e r s fo r t h e
a r c h it e c t u r e s o f L S T M a n d c o m p e t in g a p p r o a c h e s .
(cid:15) G e n e r a lly s p e a k in g , d u e t o it s c o n s t a n t e r r o r (cid:13) o w t h r o u g h C E C s w it h in m e m o r y c e lls , L S T M
r u n s in t o p r o b le m s s im ila r t o t h o s e o f fe e d fo r w a r d n e t s s e e in g t h e e n t ir e in p u t s t r in g a t o n c e .
F o r in s t a n c e , t h e r e a r e t a s k s t h a t c a n b e q u ic k ly s o lv e d b y r a n d o m w e ig h t g u e s s in g b u t n o t b y
t h e t r u n c a t e d L S T M a lg o r it h m w it h s m a ll w e ig h t in it ia liz a t io n s , s u c h a s t h e 5 0 0 - s t e p p a r it y
p r o b le m ( s e e in t r o d u c t io n t o S e c t io n 5 ) . H e r e , L S T M 's p r o b le m s a r e s im ila r t o t h e o n e s o f
a fe e d fo r w a r d n e t w it h 5 0 0 in p u t s , t r y in g t o s o lv e 5 0 0 - b it p a r it y . I n d e e d L S T M t y p ic a lly
b e h a v e s m u c h lik e a fe e d fo r w a r d n e t t r a in e d b y b a c k p r o p t h a t s e e s t h e e n t ir e in p u t . B u t
t h a t 's a ls o p r e c is e ly w h y it s o c le a r ly o u t p e r fo r m s p r e v io u s a p p r o a c h e s o n m a n y n o n - t r iv ia l
t a s k s w it h s ig n i(cid:12) c a n t s e a r c h s p a c e s .
(cid:15) L S T M d o e s n o t h a v e a n y p r o b le m s w it h t h e n o t io n o f \ r e c e n c y " t h a t g o b e y o n d t h o s e o f
o t h e r a p p r o a c h e s . A ll g r a d ie n t - b a s e d a p p r o a c h e s , h o w e v e r , s u (cid:11) e r fr o m p r a c t ic a l in a b ilit y t o
p r e c is e ly c o u n t d is c r e t e t im e s t e p s . I f it m a k e s a d i(cid:11) e r e n c e w h e t h e r a c e r t a in s ig n a l o c c u r r e d
9 9 o r 1 0 0 s t e p s a g o , t h e n a n a d d it io n a l c o u n t in g m e c h a n is m s e e m s n e c e s s a r y . E a s ie r t a s k s ,
h o w e v e r , s u c h a s o n e t h a t o n ly r e q u ir e s t o m a k e a d i(cid:11) e r e n c e b e t w e e n , s a y , 3 a n d 1 1 s t e p s ,
d o n o t p o s e a n y p r o b le m s t o L S T M . F o r in s t a n c e , b y g e n e r a t in g a n a p p r o p r ia t e n e g a t iv e
c o n n e c t io n b e t w e e n m e m o r y c e ll o u t p u t a n d in p u t , L S T M c a n g iv e m o r e w e ig h t t o r e c e n t
in p u t s a n d le a r n d e c a y s w h e r e n e c e s s a r y .
2 2

| A d v a n | t a g e s | o f L S | T M . |     |     |     |     |     |
| --------- | --------- | ------- | ----- | --- | --- | --- | --- | --- |
(cid:15) T h e c o n s t a n t e r r o r b a c k p r o p a g a t io n w it h in m e m o r y c e lls r e s u lt s in L S T M 's a b ilit y t o b r id g e
| v e | r y lo n | g t im e | la g s in | c a s e | o f p r o b | le m s s im ila | r t o t h o s e d is | c u s s e d a b o v e . |
| --- | -------- | -------- | --------- | ------- | ----------- | --------------- | -------------------- | ----------------------- |
(cid:15) F o r lo n g t im e la g p r o b le m s s u c h a s t h o s e d is c u s s e d in t h is p a p e r , L S T M c a n h a n d le n o is e ,
d is t r ib u t e d r e p r e s e n t a t io n s , a n d c o n t in u o u s v a lu e s . I n c o n t r a s t t o (cid:12) n it e s t a t e a u t o m a t a o r
h id d e n M a r k o v m o d e ls L S T M d o e s n o t r e q u ir e a n a p r io r i c h o ic e o f a (cid:12) n it e n u m b e r o f s t a t e s .
| I n | p r in c | ip le it | c a n d e | a l w it h | u n lim | it e d s t a t e | n u m b e r s . |     |
| --- | -------- | -------- | --------- | ---------- | ------- | ---------------- | --------------- | --- |
(cid:15) F o r p r o b le m s d is c u s s e d in t h is p a p e r L S T M g e n e r a liz e s w e ll | e v e n if t h e p o s it io n s o f w id e ly
s e p a r a t e d , r e le v a n t in p u t s in t h e in p u t s e q u e n c e d o n o t m a t t e r . U n lik e p r e v io u s a p p r o a c h e s ,
o u r s q u ic k ly le a r n s t o d is t in g u is h b e t w e e n t w o o r m o r e w id e ly s e p a r a t e d o c c u r r e n c e s o f a
p a r t ic u la r e le m e n t in a n in p u t s e q u e n c e , w it h o u t d e p e n d in g o n a p p r o p r ia t e s h o r t t im e la g
| t r | a in in g | e x e m | p la r s . |     |     |     |     |     |
| --- | --------- | ------- | ---------- | --- | --- | --- | --- | --- |
(cid:15) T h e r e a p p e a r s t o b e n o n e e d fo r p a r a m e t e r (cid:12) n e t u n in g . L S T M w o r k s w e ll o v e r a b r o a d r a n g e
o f p a r a m e t e r s s u c h a s le a r n in g r a t e , in p u t g a t e b ia s a n d o u t p u t g a t e b ia s . F o r in s t a n c e , t o
s o m e r e a d e r s t h e le a r n in g r a t e s u s e d in o u r e x p e r im e n t s m a y s e e m la r g e . H o w e v e r , a la r g e
le a r n in g r a t e p u s h e s t h e o u t p u t g a t e s t o w a r d s z e r o , t h u s a u t o m a t ic a lly c o u n t e r m a n d in g it s
| o w | n n e g | a t iv e | e (cid:11) e c t s . |     |     |     |     |     |
| --- | ------- | -------- | -------------------- | --- | --- | --- | --- | --- |
(cid:15) T h e L S T M a lg o r it h m 's u p d a t e c o m p le x it y p e r w e ig h t a n d t im e s t e p is e s s e n t ia lly t h a t o f
B P T T , n a m e ly O ( 1 ) . T h is is e x c e lle n t in c o m p a r is o n t o o t h e r a p p r o a c h e s s u c h a s R T R L .
| U   | n lik e fu | ll B P | T T , h o | w e v e r | , L S T M | is lo c a l in | b o t h s p a c e a | n d t im e . |
| --- | ---------- | ------ | --------- | --------- | --------- | -------------- | ------------------- | ------------ |
| 7 C | O N        | C L U  | S I O     | N         |           |                |                     |              |
E a c h m e m o r y c e ll's in t e r n a l a r c h it e c t u r e g u a r a n t e e s c o n s t a n t e r r o r (cid:13) o w w it h in it s c o n s t a n t e r r o r
c a r r o u s e l C E C , p r o v id e d t h a t t r u n c a t e d b a c k p r o p c u t s o (cid:11) e r r o r (cid:13) o w t r y in g t o le a k o u t o f m e m o r y
c e lls . T h is r e p r e s e n t s t h e b a s is fo r b r id g in g v e r y lo n g t im e la g s . T w o g a t e u n it s le a r n t o o p e n a n d
c lo s e a c c e s s t o e r r o r (cid:13) o w w it h in e a c h m e m o r y c e ll's C E C . T h e m u lt ip lic a t iv e in p u t g a t e a (cid:11) o r d s
p r o t e c t io n o f t h e C E C fr o m p e r t u r b a t io n b y ir r e le v a n t in p u t s . L ik e w is e , t h e m u lt ip lic a t iv e o u t p u t
g a t e p r o t e c t s o t h e r u n it s fr o m p e r t u r b a t io n b y c u r r e n t ly ir r e le v a n t m e m o r y c o n t e n t s .
F u t u r e w o r k . T o (cid:12) n d o u t a b o u t L S T M 's p r a c t ic a l lim it a t io n s w e in t e n d t o a p p ly it t o r e a l
w o r ld d a t a . A p p lic a t io n a r e a s w ill in c lu d e ( 1 ) t im e s e r ie s p r e d ic t io n , ( 2 ) m u s ic c o m p o s it io n , a n d
( 3 ) s p e e c h p r o c e s s in g . I t w ill a ls o b e in t e r e s t in g t o a u g m e n t s e q u e n c e c h u n k e r s ( S c h m id h u b e r
| 1 9 9 2 b , 1 | 9 9 3 ) | b y L S | T M t o | c o m b in | e t h e | a d v a n t a g e s | o f b o t h . |     |
| ------------- | ------- | ------- | ------- | ---------- | ------- | ------------------- | ------------- | --- |
| 8 A           | C K     | N O     | W L E   | D G        | M E     | N T S               |               |     |
T h a n k s t o M ik e M o z e r , W ilfr ie d B r a u e r , N ic S c h r a u d o lp h , a n d s e v e r a l a n o n y m o u s r e fe r e e s fo r v a lu -
a b le c o m m e n t s a n d s u g g e s t io n s t h a t h e lp e d t o im p r o v e a p r e v io u s v e r s io n o f t h is p a p e r ( H o c h r e it e r
a n d S c h m id h u b e r 1 9 9 5 ) . T h is w o r k w a s s u p p o r t e d b y D F G g r a n t S C H M 9 4 2 / 3 - 1 fr o m \ D e u t s c h e
| F o r s c h u | n g s g e m | e in s c | h a ft " . |       |         |     |     |     |
| ------------- | ----------- | -------- | ---------- | ----- | ------- | --- | --- | --- |
| A P P         | E N D       | I X      |            |       |         |     |     |     |
| A . 1 A       | L G O       | R I T    | H M        | D E T | A I L S |     |     |     |
I n w h a t fo llo w s , t h e in d e x k r a n g e s o v e r o u t p u t u n it s , i r a n g e s o v e r h id d e n u n it s , c j s t a n d s fo r
v
t h e j - t h m e m o r y c e ll b lo c k , c d e n o t e s t h e v - t h u n it o f m e m o r y c e ll b lo c k c j , u ; l ; m s t a n d fo r
j
| a r b it r a r | y u n it | s , t r a | n g e s o v | e r a ll | t im e s t | e p s o f a g iv | e n in p u t s e q | u e n c e . |
| -------------- | -------- | --------- | ----------- | -------- | ---------- | ---------------- | ------------------ | ----------- |
2 3

T h e g a t e u n it lo g is t ic s ig m o id ( w it h r a n g e [0 ; 1 ]) u s e d in t h e e x p e r im e n t s is
1
|            |                   |           |              | f (      | x ) =    |           |               | .        |     | ( 3 ) |
| ---------- | ----------------- | --------- | ------------ | -------- | -------- | --------- | ------------- | -------- | --- | ----- |
|            |                   |           |              |          | 1        | + e x p   | ( (cid:0) x ) |          |     |       |
| T h e fu n | c t io n h ( w it | h r a n g | e [(cid:0) 1 | ; 1 ]) u | s e d in | t h e e x | p e r im e    | n t s is |     |       |
2
|            |                   |           |              | h ( x )    | =      |                 | (cid:0)    | 1 .      |     | ( 4 ) |
| ---------- | ----------------- | --------- | ------------ | ---------- | ------ | --------------- | ---------- | -------- | --- | ----- |
|            |                   |           |              |            | 1 +    | e x p ( (cid:0) | x )        |          |     |       |
| T h e fu n | c t io n g ( w it | h r a n g | e [(cid:0) 2 | ; 2 ]) u s | e d in | t h e e x       | p e r im e | n t s is |     |       |
4
|           |                  |           |            | g ( x )  | =        |                 | (cid:0)    | 2 . |     | ( 5 ) |
| --------- | ---------------- | --------- | ---------- | -------- | -------- | --------------- | ---------- | --- | --- | ----- |
|           |                  |           |            |          | 1 +      | e x p ( (cid:0) | x )        |     |     |       |
| F o r w a | r d p a s s .    |           |            |          |          |                 |            |     |     |       |
| T h e     | n e t in p u t a | n d t h e | a c t iv a | t io n o | f h id d | e n u n         | it i a r e |     |     |       |
X
u
|     |     |     |     | n e t | i ( t ) = |     | w iu y | ( t (cid:0) 1 ) |     | ( 6 ) |
| --- | --- | --- | --- | ----- | --------- | --- | ------ | --------------- | --- | ----- |
u
i
|       |                  |           |            | y        | ( t ) = | f i ( | n e t i ( t ) | ) . |     |     |
| ----- | ---------------- | --------- | ---------- | -------- | ------- | ----- | ------------- | --- | --- | --- |
| T h e | n e t in p u t a | n d t h e | a c t iv a | t io n o | f i n   | a r e |               |     |     |     |
j
X
u
|     |     |     |     | n e t in | ( t ) = |     | w in u | y ( t (cid:0) | 1 ) | ( 7 ) |
| --- | --- | --- | --- | -------- | ------- | --- | ------ | ------------- | --- | ----- |
|     |     |     |     | j        |         |     | j      |               |     |       |
u
in j
|       |                  |           |            | y        | ( t ) = | f in  | ( n e t in | ( t ) ) . |     |     |
| ----- | ---------------- | --------- | ---------- | -------- | ------- | ----- | ---------- | --------- | --- | --- |
|       |                  |           |            |          |         |       | j          | j         |     |     |
| T h e | n e t in p u t a | n d t h e | a c t iv a | t io n o | f o u t | a r e |            |           |     |     |
j
X
u
|     |     |     | n   | e t     | ( t ) = |     | w         | y ( t (cid:0) | 1 ) | ( 8 ) |
| --- | --- | --- | --- | ------- | ------- | --- | --------- | ------------- | --- | ----- |
|     |     |     |     | o u t j |         |     | o u t j u |               |     |       |
u
o u tj
|     |     |     |     | y   | ( t ) = | f o u | t ( n e t o | u t ( t ) ) | .   |     |
| --- | --- | --- | --- | --- | ------- | ----- | ----------- | ----------- | --- | --- |
|     |     |     |     |     |         |       | j           | j           |     |     |
v
c j
T h e n e t in p u t n e t c v , t h e in t e r n a l s t a t e s c v , a n d t h e o u t p u t a c t iv a t io n y o f t h e v - t h m e m o r y
|              |                  | j        |         |     |     | j   |     |     |     |     |
| ------------ | ---------------- | -------- | ------- | --- | --- | --- | --- | --- | --- | --- |
| c e ll o f m | e m o r y c e ll | b lo c k | c a r e | :   |     |     |     |     |     |     |
j
X
u
|     |     |     | n e t c v ( | t ) = |     | w c v u y | ( t (cid:0) 1 | )   |     | ( 9 ) |
| --- | --- | --- | ----------- | ----- | --- | --------- | ------------- | --- | --- | ----- |
|     |     |     | j           |       |     | j         |               |     |     |       |
u
|     |     |     |         |       |         |               |      | (cid:16)  | (cid:17)      |     |
| --- | --- | --- | ------- | ----- | ------- | ------------- | ---- | --------- | ------------- | --- |
|     |     |     | v       |       | v       |               | in j |           | v             |     |
|     |     |     | s c j ( | t ) = | s c j ( | t (cid:0) 1 ) | + y  | ( t ) g n | e t c j ( t ) |     |
v
|       |                  |           | c j        |          | o u tj    |             | v           |     |     |     |
| ----- | ---------------- | --------- | ---------- | -------- | --------- | ----------- | ----------- | --- | --- | --- |
|       |                  |           | y (        | t ) =    | y         | ( t ) h ( s | c j ( t ) ) | .   |     |     |
| T h e | n e t in p u t a | n d t h e | a c t iv a | t io n o | f o u t p | u t u n     | it k a r    | e   |     |     |
X
|     |     |     | n e t | ( t ) | =   |         | w         | y u ( t | (cid:0) 1 ) |     |
| --- | --- | --- | ----- | ----- | --- | ------- | --------- | ------- | ----------- | --- |
|     |     |     |       | k     |     |         |           | k u     |             |     |
|     |     |     |       |       | u : | u n o t | a g a t e |         |             |     |
k
|     |     |     | y   | ( t ) | = f k | ( n e t k ( | t ) ) . |     |     |     |
| --- | --- | --- | --- | ----- | ----- | ----------- | ------- | --- | --- | --- |
T h e b a c k w a r d p a s s t o b e d e s c r ib e d la t e r is b a s e d o n t h e fo llo w in g t r u n c a t e d b a c k p r o p fo r m u la e .
A p p r o x i m a t e d e r i v a t i v e s f o r t r u n c a t e d b a c k p r o p . T h e t r u n c a t e d v e r s io n ( s e e S e c t io n 4 )
o n ly a p p r o x im a t e s t h e p a r t ia l d e r iv a t iv e s , w h ic h is r e (cid:13) e c t e d b y t h e \ (cid:25) tr " s ig n s in t h e n o t a t io n
b e lo w . I t t r u n c a t e s e r r o r (cid:13) o w o n c e it le a v e s m e m o r y c e lls o r g a t e u n it s . T r u n c a t io n e n s u r e s t h a t
t h e r e a r e n o lo o p s a c r o s s w h ic h a n e r r o r t h a t le ft s o m e m e m o r y c e ll t h r o u g h it s in p u t o r in p u t
g a t e c a n r e e n t e r t h e c e ll t h r o u g h it s o u t p u t o r o u t p u t g a t e . T h is in t u r n e n s u r e s c o n s t a n t e r r o r
| (cid:13) o w t h | r o u g h t h e m | e m o r y | c e ll's | C E C . |     |     |     |     |     |     |
| ---------------- | ----------------- | --------- | -------- | ------- | --- | --- | --- | --- | --- | --- |
2 4

I n t h e t r u n c a t e d b a c k p r o p v e r s io n , t h e fo llo w in g d e r iv a t iv e s a r e r e p la c e d b y z e r o :
@ n e t ( t ) in j
(cid:25) 0 8 u ; tr u @ y ( t (cid:0) 1 )
@ n e t ( t ) o u tj
(cid:25) 0 8 u ; tr u @ y ( t (cid:0) 1 )
a n d
@ n e t ( t ) c j
(cid:25) 0 8 u : tr u @ y ( t (cid:0) 1 )
T h e r e fo r e w e g e t
in j @ n e t ( t ) @ y ( t ) in j 0
= f ( n e t (cid:25) 0 8 u ; ( t ) ) in tr in j j u u @ y ( t (cid:0) 1 ) @ y ( t (cid:0) 1 )
o u tj @ n e t ( t ) @ y ( t ) o u tj 0
= f ( n e t (cid:25) 0 8 u ; ( t ) ) o u t tr o u t j j u u @ y ( t (cid:0) 1 ) @ y ( t (cid:0) 1 )
a n d
c c c c j j j j @ n e t ( t ) @ n e t ( t ) @ n e t ( t ) ( t ) @ y ( t ) ( t ) ( t ) @ y @ y @ y o u t in c j j j
= + + (cid:25) 0 tr u u u u @ y ( t (cid:0) 1 ) @ n e t ( t ) @ y ( t (cid:0) 1 ) @ n e t ( t ) @ y ( t (cid:0) 1 ) @ n e t ( t ) @ y ( t (cid:0) 1 ) o u t in c j j j
v v
T h is im p lie s fo r a ll w n o t o n c o n n e c t io n s t o c ; i n ; o u t ( t h a t is , l 62 f c ; i n ; o u t g ) : lm j j j j j j
v v c c u X j j @ y @ y ( t (cid:0) 1 ) @ y ( t ) ( t )
= (cid:25) 0 : tr u @ w @ y ( t (cid:0) 1 ) @ w lm lm
u
T h e t r u n c a t e d d e r iv a t iv e s o f o u t p u t u n it k a r e :
!
k u X @ y ( t ) @ y ( t (cid:0) 1 ) 0 m
= f + (cid:14) y ( t (cid:0) 1 ) (cid:25) ( n e t ( t ) ) w k l tr k k u k
@ w @ w lm lm
u : u n o t a g a t e
0
v v S S j j c c X X X X j j (cid:0) (cid:1) @ y ( t (cid:0) @ y ( t (cid:0) 1 ) 0 @ v v v f + (cid:14) + (cid:14) w ( n e t ( t ) ) (cid:14) w in l o u t l k c k c l k c j j k j j j @ w @ w lm lm
v = 1 v = 1 j j
!
i X @ y ( t (cid:0) 1 ) m
w + (cid:14) y ( t (cid:0) 1 ) = k i k l
@ w lm
i: i h id d e n u n it
8
m
y ( t (cid:0) 1 ) l = k >>
v > c > j > @ y ( t(cid:0) 1 ) v < v l = c w k c j @ w j lm 0 v c , f ( n e t ( t ) ) k P k j S @ y ( t(cid:0) 1 ) j > v w l = i n O R l = o u t > k c j j v = 1 > @ w j lm > i P > @ y ( t(cid:0) 1 ) :
w l o t h e r w is e k i i: i h id d e n u n it @ w lm
w h e r e (cid:14) is t h e K r o n e c k e r d e lt a ( (cid:14) = 1 if a = b a n d 0 o t h e r w is e ) , a n d S is t h e s iz e o f m e a b j
c e ll b lo c k c . T h e t r u n c a t e d d e r iv a t iv e s o f a h id d e n u n it i t h a t is n o t p a r t o f a m e m o r y c e ll j
i
@ n e t ( t ) @ y ( t ) i m 0 0
( n e t ( t ) ) ( n e t ( t ) ) y ( t (cid:0) 1 ) . = f (cid:25) (cid:14) f i i tr li i i
@ w @ w lm lm
( N o t e : h e r e it w o u ld b e p o s s ib le t o u s e t h e fu ll g r a d ie n t w it h o u t a (cid:11) e c t in g c o n s t a n t e r r o r
t h r o u g h in t e r n a l s t a t e s o f m e m o r y c e lls .)
2 5
8 u :
( 1 0 )
1 ) +
m o r y
a r e :
( 1 1 )
(cid:13) o w

C e ll b lo c k c 's t r u n c a t e d d e r iv a t iv e s a r e : j
in j @ n e t ( t ) @ y ( t ) in j 0 0 m
= f ( n e t (cid:25) (cid:14) f ( n e t ( t ) ) ( t ) ) y ( t (cid:0) 1 ) . in tr in l in j j j in in j j
@ w @ w lm lm
o u tj @ n e t ( t ) @ y ( t ) o u tj 0 0 m
= f ( n e t (cid:25) (cid:14) f ( n e t ( t ) ) ( t ) ) y ( t (cid:0) 1 ) . o u t tr o u t l o u t j j j o u t o u t j j
@ w @ w lm lm
(cid:16) (cid:17) (cid:16) (cid:17) in v v v j @ n e t ( @ s ( t ) @ s ( t (cid:0) 1 ) c c c @ y ( t ) j j j in 0 j v v n e t ( t ) = + g n e t ( t ) + y ( t ) g c c j j @ w @ w @ w @ w lm lm lm lm
(cid:16) (cid:17) (cid:16) (cid:17) in v j @ s ( t (cid:0) 1 ) c @ y ( t ) j
v v (cid:14) + (cid:14) + (cid:14) g n e t ( t ) + in l c l in l c j j j j @ w @ w lm lm
(cid:16) (cid:17) v @ n e t ( t ) c j in 0 j v v n e t ( t ) (cid:14) y ( t ) g = c c l j j @ w lm
(cid:16) (cid:17) (cid:16) (cid:17) v @ s ( t (cid:0) 1 ) c j 0 m
v v (cid:14) + (cid:14) + (cid:14) f ( n e t ( t ) ) g n e t ( t ) y ( t in l c l in l in c j in j j j j j @ w lm
(cid:16) (cid:17)
m in 0 j v v n e t ( t ) y ( t (cid:0) 1 ) . (cid:14) y ( t ) g c c l j j
v
c o u t v j @ s ( t ) j c @ y ( t ) @ y ( t ) j o u t 0 j v v = h ( s y ( t ) (cid:25) ( t ) ) + h ( s ( t ) ) c tr c j j @ w @ w @ w lm lm lm
(cid:16) (cid:17) o u t v j @ s ( t ) c ( t ) @ y j o u t 0 j v v v (cid:14) h ( s y ( t ) ( t ) ) + (cid:14) + (cid:14) h ( s ( t ) ) o u t l c in l c l c j j j j j @ w @ w lm lm
T o e (cid:14) c ie n t ly u p d a t e t h e s y s t e m a t t im e t , t h e o n ly ( t r u n c a t e d ) d e r iv a t iv e s t h a t n e e d
v @ s ( t(cid:0) 1 ) c
j v
a t t im e t (cid:0) 1 a r e , w h e r e l = c o r l = i n . j j @ w lm
B a c k w a r d p a s s . W e w ill d e s c r ib e t h e b a c k w a r d p a s s o n ly fo r t h e p a r t ic u la r ly e (cid:14) c ie n
g r a d ie n t v e r s io n " o f t h e L S T M a lg o r it h m . F o r s im p lic it y w e w ill u s e e q u a l s ig n s
a p p r o x im a t io n s a r e m a d e a c c o r d in g t o t h e t r u n c a t e d b a c k p r o p e q u a t io n s a b o v e .
T h e s q u a r e d e r r o r a t t im e t is g iv e n b y
X (cid:0) (cid:1) 2 k k
E ( t ) = t ( t ) (cid:0) y ( t ) ,
k : k o u t p u t u n it
k
w h e r e t ( t ) is o u t p u t u n it k 's t a r g e t a t t im e t .
T im e t 's c o n t r ib u t io n t o w 's g r a d ie n t - b a s e d u p d a t e w it h le a r n in g r a t e (cid:11) is lm
@ E ( t )
(cid:1) w ( t ) = (cid:0) (cid:11) . lm
@ w lm
W e d e (cid:12) n e s o m e u n it l 's e r r o r a t t im e s t e p t b y
@ E ( t )
. e ( t ) := (cid:0) l
@ n e t ( t ) l
U s in g ( a lm o s t ) s t a n d a r d b a c k p r o p , w e (cid:12) r s t c o m p u t e u p d a t e s fo r w e ig h t s t o o u t p u t u
w e ig h t s t o h id d e n u n it s ( l = i ) a n d w e ig h t s t o o u t p u t g a t e s ( l = o u t ) . W e o b t a j
fo r m u la e ( 1 0 ) , ( 1 1 ) , ( 1 3 ) ) :
(cid:0) (cid:1)
0 k k
( n e t ( t ) ) t ( t ) (cid:0) y ( t ) , l = k ( o u t p u t ) : e ( t ) = f k k k
X
0
( n e t ( t ) ) w e ( t ) , l = i ( h id d e n ) : e ( t ) = f i i k i k i
k : k o u t p u t u n it
2 6
t ) (cid:25) tr
(cid:0) 1 ) +
.
t o b e s t
t \ t r u n c
e v e n w
n it s ( l =
in ( c o m
(
(
(
(
o
a
h
(
(
(
p
(
(
1 2 )
1 3 )
1 4 )
1 5 )
r e d
t e d
e r e
1 6 )
1 7 )
1 8 )
k ) ,
a r e
1 9 )
2 0 )

|     |     |     |     |     |       |     |     | l = o | u t j ( o u | t p u t g a | t e s ) : | ( 2 1 ) |
| --- | --- | --- | --- | --- | ----- | --- | --- | ----- | ----------- | ----------- | --------- | ------- |
|     |     |     |     |     | 0     |     |     |       |             |             | 1         |         |
|     |     |     |     |     | X S j |     |     | X     |             |             |           |         |
0
|            | e (             | t ) = f  | ( n e t      | ( t       | ) ) @   | h ( s v | ( t ) )   |           | w          | v e ( t | ) A . |     |
| ---------- | --------------- | -------- | ------------ | --------- | ------- | ------- | --------- | --------- | ---------- | ------- | ----- | --- |
|            | o u t j         |          | o u tj       | o u t j   |         | c j     |           |           |            | k c j k |       |     |
|            |                 |          |              |           | v = 1   |         | k :       | k o u t p | u t u n it |         |       |     |
| F o r a ll | p o s s ib le l | t im e t | 's c o n t r | ib u t io | n t o w | 's u    | p d a t e | is        |            |         |       |     |
lm
|     |     |     |     | (cid:1) w | ( t ) = | (cid:11) e ( t | ) y m ( t | (cid:0) 1 ) . |     |     |     | ( 2 2 ) |
| --- | --- | --- | --- | --------- | ------- | -------------- | --------- | ------------- | --- | --- | --- | ------- |
|     |     |     |     | lm        |         | l              |           |               |     |     |     |         |
T h e r e m a in in g u p d a t e s fo r w e ig h t s t o in p u t g a t e s ( l = i n ) a n d t o c e ll u n it s ( l = c v ) a r e le s s
|               |               |                  |         |            |               |          |           |     | j   |     | j   |     |
| ------------- | ------------- | ---------------- | ------- | ---------- | ------------- | -------- | --------- | --- | --- | --- | --- | --- |
| c o n v e n t | io n a l. W e | d e (cid:12) n e | s o m e | in t e r n | a l s t a t e | s c v 's | e r r o r | :   |     |     |     |     |
j
|     |     |     | @       | E ( t ) |     |     |     |     |     |     |     |         |
| --- | --- | --- | ------- | ------- | --- | --- | --- | --- | --- | --- | --- | ------- |
|     | e   | :=  | (cid:0) |         | =   |     |     |     |     |     |     | ( 2 3 ) |
s c v
|     |     | j   | @   | s c v ( t ) |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | ----------- | --- | --- | --- | --- | --- | --- | --- | --- |
j
X
|     |     |     |       |             |               | 0       | v           |           |                | v           |         |     |
| --- | --- | --- | ----- | ----------- | ------------- | ------- | ----------- | --------- | -------------- | ----------- | ------- | --- |
|     |     |     | f o u | t j ( n e t | o u t j ( t ) | ) h ( s | c j ( t ) ) |           |                | w k c j e k | ( t ) . |     |
|     |     |     |       |             |               |         |             | k : k o u | t p u t u n it |             |         |     |
v
| W e | o b t a in fo r | l = i n | j o r l = | c j ; v | = 1 ; : | : : ; S j |     |     |     |     |     |     |
| --- | --------------- | ------- | --------- | ------- | ------- | --------- | --- | --- | --- | --- | --- | --- |
S j
|     |     |     |     |         | X     |     | @ s     | v ( t ) |     |     |     |         |
| --- | --- | --- | --- | ------- | ----- | --- | ------- | ------- | --- | --- | --- | ------- |
|     |     |     |     | @ E     | ( t ) |     |         | c j     |     |     |     |         |
|     |     |     |     | (cid:0) | =     | e s | v ( t ) | .       |     |     |     | ( 2 4 ) |
|     |     |     |     | @ w     |       | c   | j @     | w       |     |     |     |         |
|     |     |     |     |         | lm v  | = 1 |         | lm      |     |     |     |         |
T h e d e r iv a t iv e s o f t h e in t e r n a l s t a t e s w it h r e s p e c t t o w e ig h t s a n d t h e c o r r e s p o n d in g w e ig h t
| u p d a t e s | a r e a s fo | llo w s ( | c o m p a r | e e x p         | r e s s io n | ( 1 4 ) ) | :           |            |              |              |               |         |
| ------------- | ------------ | --------- | ----------- | --------------- | ------------ | --------- | ----------- | ---------- | ------------ | ------------ | ------------- | ------- |
|               |              |           |             |                 |              |           |             | l =        | i n j (      | in p u t g a | t e s ) :     | ( 2 5 ) |
|               | @ s c v (    | t )       | @ s c v     | ( t (cid:0) 1 ) |              |           |             |            |              |              |               |         |
|               | j            |           | j           |                 |              |           | v           | 0          |              | m            |               |         |
|               |              | =         |             |                 | +            | g ( n e t | c j ( t ) ) | f in j ( n | e t in j ( t | ) ) y ( t    | (cid:0) 1 ) ; |         |
|               | @ w in       | m         | @ w         | in m            |              |           |             |            |              |              |               |         |
|               |              | j         |             | j               |              |           |             |            |              |              |               |         |
t h e r e fo r e t im e t 's c o n t r ib u t io n t o w in j m 's u p d a t e is ( c o m p a r e e x p r e s s io n ( 1 0 ) ) :
|     |     |     |         |        |                  | X S j |       | v             |     |     |     |         |
| --- | --- | --- | ------- | ------ | ---------------- | ----- | ----- | ------------- | --- | --- | --- | ------- |
|     |     |     |         |        |                  |       |       | @ s c j ( t ) |     |     |     |         |
|     |     |     | (cid:1) | w      | ( t ) = (cid:11) | e     | ( t ) |               | .   |     |     | ( 2 6 ) |
|     |     |     |         | in j m |                  |       | s c v |               |     |     |     |         |
|     |     |     |         |        |                  |       | j     | @ w in j m    |     |     |     |         |
v = 1
| S im ila r | ly w e g e t | ( c o m p | a r e e x p | r e s s io n | ( 1 4 ) ) | :   |     |     |     |     |     |     |
| ---------- | ------------ | --------- | ----------- | ------------ | --------- | --- | --- | --- | --- | --- | --- | --- |
v
|     |     |     |     |     |     |     |     | l = | c ( m | e m o r y c | e lls ) : | ( 2 7 ) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | ----- | ----------- | --------- | ------- |
j
|     | @ s c v ( | t ) | @ s c v ( | t (cid:0) 1 ) |     |         |             |            |              |           |               |     |
| --- | --------- | --- | --------- | ------------- | --- | ------- | ----------- | ---------- | ------------ | --------- | ------------- | --- |
|     | j         |     | j         |               |     | 0       |             |            |              | m         |               |     |
|     |           | =   |           |               | + g | ( n e t | c v ( t ) ) | f in j ( n | e t in j ( t | ) ) y ( t | (cid:0) 1 ) ; |     |
|     | @ w c v   | m   | @ w       | c v m         |     |         | j           |            |              |           |               |     |
|     | j         |     |           | j             |     |         |             |            |              |           |               |     |
t h e r e fo r e t im e t 's c o n t r ib u t io n t o w v 's u p d a t e is ( c o m p a r e e x p r e s s io n ( 1 0 ) ) :
|     |     |     |     | c           | j m     |            |       |           |     |     |     |         |
| --- | --- | --- | --- | ----------- | ------- | ---------- | ----- | --------- | --- | --- | --- | ------- |
|     |     |     |     |             |         |            | @ s   | c v ( t ) |     |     |     |         |
|     |     |     |     | (cid:1) w v | ( t ) = | (cid:11) e | ( t ) | j .       |     |     |     | ( 2 8 ) |
|     |     |     |     | c j         | m       | s c v      |       |           |     |     |     |         |
|     |     |     |     |             |         | j          | @ w   | c v m     |     |     |     |         |
j
A ll w e n e e d t o im p le m e n t fo r t h e b a c k w a r d p a s s a r e e q u a t io n s ( 1 9 ) , ( 2 0 ) , ( 2 1 ) , ( 2 2 ) , ( 2 3 ) , ( 2 5 ) ,
( 2 6 ) , ( 2 7 ) , ( 2 8 ) . E a c h w e ig h t 's t o t a l u p d a t e is t h e s u m o f t h e c o n t r ib u t io n s o f a ll t im e s t e p s .
C o m p u t a t i o n a l c o m p l e x i t y . L S T M 's u p d a t e c o m p le x it y p e r t im e s t e p is
|     |     |     | O   | ( K H | + K C S | + H | I + C | S I ) = | O ( W ) ; |     |     | ( 2 9 ) |
| --- | --- | --- | --- | ----- | ------- | --- | ----- | ------- | --------- | --- | --- | ------- |
w h e r e K is t h e n u m b e r o f o u t p u t u n it s , C is t h e n u m b e r o f m e m o r y c e ll b lo c k s , S > 0 is t h e s iz e
o f t h e m e m o r y c e ll b lo c k s , H is t h e n u m b e r o f h id d e n u n it s , I is t h e ( m a x im a l) n u m b e r o f u n it s
| fo r w a r d | - c o n n e c t e | d t o m | e m o r y | c e lls , | g a t e u n | it s a n | d h id | d e n u n | it s , a n d |         |           |     |
| ------------ | ----------------- | ------- | --------- | --------- | ----------- | -------- | ------ | --------- | ------------ | ------- | --------- | --- |
|              | W =               | K H     | + K C S   | + C S     | I + 2 C     | I + H    | I =    | O ( K H   | + K C        | S + C S | I + H I ) |     |
2 7

is t h e n u m b e r o f w e ig h t s . E x p r e s s io n ( 2 9 ) is o b t a in e d b y c o n s id e r in g a ll c o m p u t a t io n s o f t h e
b a c k w a r d p a s s : e q u a t io n ( 1 9 ) n e e d s K s t e p s ; ( 2 0 ) n e e d s K H s t e p s ; ( 2 1 ) n e e d s K S C s t e p s ; ( 2 2 )
n e e d s K ( H + C ) s t e p s fo r o u t p u t u n it s , H I s t e p s fo r h id d e n u n it s , C I s t e p s fo r o u t p u t g a t e s ;
( 2 3 ) n e e d s K C S s t e p s ; ( 2 5 ) n e e d s C S I s t e p s ; ( 2 6 ) n e e d s C S I s t e p s ; ( 2 7 ) n e e d s C S I s t e p s ;
( 2 8 ) n e e d s C S I s t e p s . T h e t o t a l is K + 2 K H + K C + 2 K S C + H I + C I + 4 C S I s t e p s , o r
O ( K H + K S C + H I + C S I ) s t e p s . W e c o n c lu d e : L S T M a lg o r it h m 's u p d a t e c o m p le x it y p e r t im e
s t e p is ju s t lik e B P T T 's fo r a fu lly r e c u r r e n t n e t .
v @ s c
j
A t a g iv e n t im e s t e p , o n ly t h e 2 C S I m o s t r e c e n t v a lu e s fr o m e q u a t io n s ( 2 5 ) a n d ( 2 7 )
@ w lm
n e e d t o b e s t o r e d . H e n c e L S T M 's s t o r a g e c o m p le x it y a ls o is O ( W ) | it d o e s n o t d e p e n d o n t h e
in p u t s e q u e n c e le n g t h .
A . 2 E R R O R F L O W
W e c o m p u t e h o w m u c h a n e r r o r s ig n a l is s c a le d w h ile (cid:13) o w in g b a c k t h r o u g h a m e m o r y c e ll fo r q t im e
s t e p s . A s a b y - p r o d u c t , t h is a n a ly s is r e c o n (cid:12) r m s t h a t t h e e r r o r (cid:13) o w w it h in a m e m o r y c e ll's C E C is
in d e e d c o n s t a n t , p r o v id e d t h a t t r u n c a t e d b a c k p r o p c u t s o (cid:11) e r r o r (cid:13) o w t r y in g t o le a v e m e m o r y c e lls
( s e e a ls o S e c t io n 3 .2 ) . T h e a n a ly s is a ls o h ig h lig h t s a p o t e n t ia l fo r u n d e s ir a b le lo n g - t e r m d r ift s o f
s ( s e e ( 2 ) b e lo w ) , a s w e ll a s t h e b e n e (cid:12) c ia l, c o u n t e r m a n d in g in (cid:13) u e n c e o f n e g a t iv e ly b ia s e d in p u t c j
g a t e s ( s e e ( 3 ) b e lo w ) .
U s in g t h e t r u n c a t e d b a c k p r o p le a r n in g r u le , w e o b t a in
@ s ( t (cid:0) k ) c j
= ( 3 0 )
@ s ( t (cid:0) k (cid:0) 1 ) c j
in j (cid:0) (cid:1) (cid:0) (cid:1) @ n e t ( t (cid:0) k ) ( t (cid:0) k ) @ y c j in 0 j
1 + g n e t ( t (cid:0) k ) + y ( t (cid:0) k ) g = n e t ( t (cid:0) k ) c c j j
@ s ( t (cid:0) k (cid:0) 1 ) @ s ( t (cid:0) k (cid:0) 1 ) c c j j
(cid:21) (cid:20)
u in j X (cid:0) (cid:1) ( t (cid:0) k ) @ y ( t (cid:0) k (cid:0) 1 ) @ y
g n e t ( t (cid:0) k ) + 1 + c j u @ y ( t (cid:0) k (cid:0) 1 ) @ s ( t (cid:0) k (cid:0) 1 ) c j u
(cid:21) (cid:20)
u X (cid:0) (cid:1) @ n e t ( t (cid:0) k ) @ y ( t (cid:0) k (cid:0) 1 ) c j in 0 j
y ( t (cid:0) k ) g (cid:25) 1 : n e t ( t (cid:0) k ) tr c j u @ y ( t (cid:0) k (cid:0) 1 ) @ s ( t (cid:0) k (cid:0) 1 ) c j u
T h e (cid:25) s ig n in d ic a t e s e q u a lit y d u e t o t h e fa c t t h a t t r u n c a t e d b a c k p r o p r e p la c e s b y z e r o t h e tr
in @ n e t ( t(cid:0) k ) j c @ y ( t(cid:0) k ) j
8 u a n d 8 u . fo llo w in g d e r iv a t iv e s : u u @ y ( t(cid:0) k (cid:0) 1 ) @ y ( t(cid:0) k (cid:0) 1 )
I n w h a t fo llo w s , a n e r r o r # ( t ) s t a r t s (cid:13) o w in g b a c k a t c 's o u t p u t . W e r e d e (cid:12) n e j j
X
# ( t ) := w # ( t + 1 ) . ( 3 1 ) j ic i j
i
F o llo w in g t h e d e (cid:12) n it io n s / c o n v e n t io n s o f S e c t io n 3 .1 , w e c o m p u t e e r r o r (cid:13) o w fo r t h e t r u n c a t e d
b a c k p r o p le a r n in g r u le . T h e e r r o r o c c u r r in g a t t h e o u t p u t g a t e is
o u t c j j @ y ( t ) @ y ( t )
# ( t ) (cid:25) # ( t ) . ( 3 2 ) o u t tr j j o u tj @ n e t ( t ) @ y ( t ) o u tj
T h e e r r o r o c c u r r in g a t t h e in t e r n a l s t a t e is
c j @ s ( t + 1 ) @ y ( t ) c j
# ( t ) = # ( t + 1 ) + # ( t ) . ( 3 3 ) s s j c c j j @ s ( t ) @ s ( t ) c c j j
P
S in c e w e u s e t r u n c a t e d b a c k p r o p w e h a v e # ( t ) = w # ( t + 1 ) ; j ic i j i, i n o g a t e a n d n o m e m o r y c e ll
t h e r e fo r e w e g e t
X @ # ( t + 1 ) @ # ( t ) j i
w = (cid:25) 0 . ( 3 4 ) ic tr j
@ # ( t + 1 ) @ # ( t + 1 ) s s c c j j i
2 8

m
T
T
c
n
W
W
e
c
e
o
c
o
(
T h e p r e v io u s e q u a t io n s ( 3 3 ) a n d ( 3 4 ) im p ly c o n s t a n t e r r o r (cid:13) o w t h r o u g h in t e r n a l s t a t e s o f
e m o r y c e lls :
@ # ( t ) s @ s ( t + 1 ) c c j j
= (cid:25) 1 . ( 3 5 ) tr
@ # ( t + 1 ) @ s ( t ) s c c j j
h e e r r o r o c c u r r in g a t t h e m e m o r y c e ll in p u t is
@ g ( n e t @ s ( t ) ) ( t ) c c j j
# # ( t ) . ( 3 6 ) ( t ) = c s j c j @ n e t @ g ( n e t ( t ) ( t ) ) c c j j
h e e r r o r o c c u r r in g a t t h e in p u t g a t e is
in j @ s ( t ) @ y ( t ) c j
# ( t ) . ( 3 7 ) # ( t ) (cid:25) s in tr c j in j j @ n e t @ y ( t ) ) ( t ) in j
N o e x t e r n a l e r r o r (cid:13) o w . E r r o r s a r e p r o p a g a t e d b a c k fr o m u n it s l t o u n it v a lo n g o u t g o in g
o n n e c t io n s w it h w e ig h t s w . T h is \ e x t e r n a l e r r o r " ( n o t e t h a t fo r c o n v e n t io n a l u n it s t h e r e is lv
o t h in g b u t e x t e r n a l e r r o r ) a t t im e t is
v X @ n e t ( t + 1 ) @ y ( t ) l e
# ( t + 1 ) . ( 3 8 ) # ( t ) = l v v @ n e t ( t ) @ y ( t ) v
l
e o b t a in
e
@ # ( t (cid:0) 1 ) v
= ( 3 9 )
@ # ( t ) j
(cid:18) (cid:19)
v @ n e t ( t ) @ n e t ( t ) @ n e t ( t ) @ # ( t ) @ # ( t ) @ # ( t ) @ y ( t (cid:0) 1 ) o u t in c o u t in c j j j j j j
+ + (cid:25) 0 . tr v v v @ n e t ( t (cid:0) 1 ) @ # ( t ) @ y ( t (cid:0) 1 ) @ # ( t ) @ y ( t (cid:0) 1 ) @ # ( t ) @ y ( t (cid:0) 1 ) v j j j
e o b s e r v e : t h e e r r o r # a r r iv in g a t t h e m e m o r y c e ll o u t p u t is n o t b a c k p r o p a g a t e d t o u n it s v v ia j
x t e r n a l c o n n e c t io n s t o i n ; o u t ; c . j j j
E r r o r (cid:13) o w w i t h i n m e m o r y c e l l s . W e n o w fo c u s o n t h e e r r o r b a c k (cid:13) o w w it h in a m e m o r y
e ll's C E C . T h is is a c t u a lly t h e o n ly t y p e o f e r r o r (cid:13) o w t h a t c a n b r id g e s e v e r a l t im e s t e p s . S u p p o s e
r r o r # ( t ) a r r iv e s a t c 's o u t p u t a t t im e t a n d is p r o p a g a t e d b a c k fo r q s t e p s u n t il it r e a c h e s i n j j j
@ # ( t(cid:0) q ) v
r t h e m e m o r y c e ll in p u t g ( n e t ) . I t is s c a le d b y a fa c t o r o f , w h e r e v = i n ; c . W e (cid:12) r s t c j j j @ # ( t) j
o m p u t e
8 c j @ y ( t)
< q = 0 @ # ( t (cid:0) q ) s @ s ( t) c c j j
(cid:25) . ( 4 0 ) ( t(cid:0) q + 1 ) tr @ # @ s ( t(cid:0) q + 1 ) s c c j j : @ # ( t ) j q > 0
@ s ( t(cid:0) q ) @ # ( t) c j j
E x p a n d in g e q u a t io n ( 4 0 ) , w e o b t a in
@ # ( t (cid:0) q ) s @ # ( t (cid:0) q ) @ # ( t (cid:0) q ) c v v j
(cid:25) (cid:25) ( 4 1 ) tr tr
@ # ( t ) @ # ( t (cid:0) q ) @ # ( t ) j s j c j
!
1 c Y j @ s ( t (cid:0) m + 1 ) @ # ( t (cid:0) q ) @ y ( t ) c v j
(cid:25) tr
@ # ( t (cid:0) q ) @ s ( t (cid:0) m ) @ s ( t ) s c c c j j j m = q
(cid:26)
0 in j g ( n e t ( t (cid:0) q ) y ( t (cid:0) q ) v = c c j o u t 0 j j
y ( t ) h ( s ( t ) ) . c 0 j g ( n e t ( t (cid:0) q ) f ( n e t ( t (cid:0) q ) ) v = i n c in j j j in j
C o n s id e r t h e fa c t o r s in t h e p r e v io u s e q u a t io n 's la s t e x p r e s s io n . O b v io u s ly , e r r o r (cid:13) o w is s c a le d
n ly a t t im e s t ( w h e n it e n t e r s t h e c e ll) a n d t (cid:0) q ( w h e n it le a v e s t h e c e ll) , b u t n o t in b e t w e e n
c o n s t a n t e r r o r (cid:13) o w t h r o u g h t h e C E C ) . W e o b s e r v e :
2 9

o u tj
( 1 ) T h e o u t p u t g a t e 's e (cid:11) e c t is : y ( t ) s c a le s d o w n t h o s e e r r o r s t h a t c a n b e r e d u c e d e a r ly
d u r in g t r a in in g w it h o u t u s in g t h e m e m o r y c e ll. L ik e w is e , it s c a le s d o w n t h o s e e r r o r s r e s u lt in g
fr o m u s in g ( a c t iv a t in g / d e a c t iv a t in g ) t h e m e m o r y c e ll a t la t e r t r a in in g s t a g e s | w it h o u t t h e o u t p u t
g a t e , t h e m e m o r y c e ll m ig h t fo r in s t a n c e s u d d e n ly s t a r t c a u s in g a v o id a b le e r r o r s in s it u a t io n s t h a t
a lr e a d y s e e m e d u n d e r c o n t r o l ( b e c a u s e it w a s e a s y t o r e d u c e t h e c o r r e s p o n d in g e r r o r s w it h o u t
m e m o r y c e lls ) . S e e \ o u t p u t w e ig h t c o n (cid:13) ic t " a n d \ a b u s e p r o b le m " in S e c t io n s 3 / 4 .
( 2 ) I f t h e r e a r e la r g e p o s it iv e o r n e g a t iv e s c ( t ) v a lu e s ( b e c a u s e s c h a s d r ift e d s in c e t im e s t e p
|     |     |     |     | j   | j   |     |
| --- | --- | --- | --- | --- | --- | --- |
0
t (cid:0) q ) , t h e n h ( s c j ( t ) ) m a y b e s m a ll ( a s s u m in g t h a t h is a lo g is t ic s ig m o id ) . S e e S e c t io n 4 . D r ift s
o f t h e m e m o r y c e ll's in t e r n a l s t a t e s c j c a n b e c o u n t e r m a n d e d b y n e g a t iv e ly b ia s in g t h e in p u t g a t e
i n ( s e e S e c t io n 4 a n d n e x t p o in t ) . R e c a ll fr o m S e c t io n 4 t h a t t h e p r e c is e b ia s v a lu e d o e s n o t
j
| m a t t e r m | u c h . |     |     |     |     |     |
| ------------- | ------- | --- | --- | --- | --- | --- |
|               | in      | 0   |     |     |     |     |
( 3 ) y j ( t (cid:0) q ) a n d f ( n e t in ( t (cid:0) q ) ) a r e s m a ll if t h e in p u t g a t e is n e g a t iv e ly b ia s e d ( a s s u m e
in j j
f in j is a lo g is t ic s ig m o id ) . H o w e v e r , t h e p o t e n t ia l s ig n i(cid:12) c a n c e o f t h is is n e g lig ib le c o m p a r e d t o t h e
| p o t e n t ia | l s ig n i(cid:12) c a n c | e o f d r ift s o f | t h e in t e r n a l | s t a t e s c . |     |     |
| -------------- | -------------------------- | ------------------- | -------------------- | --------------- | --- | --- |
j
S o m e o f t h e fa c t o r s a b o v e m a y s c a le d o w n L S T M 's o v e r a ll e r r o r (cid:13) o w , b u t n o t in a m a n n e r
t h a t d e p e n d s o n t h e le n g t h o f t h e t im e la g . T h e (cid:13) o w w ill s t ill b e m u c h m o r e e (cid:11) e c t iv e t h a n a n
| e x p o n e n | t ia lly ( o f o r d | e r q ) d e c a y in | g (cid:13) o w w it h | o u t m e m o r y c e lls | .   |     |
| ------------- | -------------------- | -------------------- | --------------------- | ------------------------- | --- | --- |
| R e f e r     | e n c e s            |                      |                       |                           |     |     |
A lm e id a , L . B . ( 1 9 8 7 ) . A le a r n in g r u le fo r a s y n c h r o n o u s p e r c e p t r o n s w it h fe e d b a c k in a c o m b in a -
t o r ia l e n v ir o n m e n t . I n I E E E 1 s t I n t e r n a t io n a l C o n fe r e n c e o n N e u r a l N e t w o r k s , S a n D ie g o ,
| v o lu | m e 2 , p a g e s | 6 0 9 { 6 1 8 . |     |     |     |     |
| ------ | ----------------- | --------------- | --- | --- | --- | --- |
B a ld i, P . a n d P in e d a , F . ( 1 9 9 1 ) . C o n t r a s t iv e le a r n in g a n d n e u r a l o s c illa t o r . N e u r a l C o m p u t a t io n ,
| 3 :5 2 | 6 { 5 4 5 . |     |     |     |     |     |
| ------ | ----------- | --- | --- | --- | --- | --- |
B e n g io , Y . a n d F r a s c o n i, P . ( 1 9 9 4 ) . C r e d it a s s ig n m e n t t h r o u g h t im e : A lt e r n a t iv e s t o b a c k p r o p a g a -
t io n . I n C o w a n , J . D ., T e s a u r o , G ., a n d A ls p e c t o r , J ., e d it o r s , A d v a n c e s in N e u r a l I n fo r m a t io n
| P r o | c e s s in g S y s t | e m s 6 , p a g e s | 7 5 { 8 2 . S a n | M a t e o , C A : M o r | g a n K a u fm | a n n . |
| ----- | -------------------- | ------------------- | ----------------- | ----------------------- | -------------- | ------- |
B e n g io , Y ., S im a r d , P ., a n d F r a s c o n i, P . ( 1 9 9 4 ) . L e a r n in g lo n g - t e r m d e p e n d e n c ie s w it h g r a d ie n t
| d e s c | e n t is d i(cid:14) c | u lt . I E E E T r | a n s a c t io n s o | n N e u r a l N e t w o | r k s , 5 ( 2 ) :1 5 7 | { 1 6 6 . |
| ------- | ---------------------- | ------------------ | -------------------- | ----------------------- | ---------------------- | --------- |
C le e r e m a n s , A ., S e r v a n - S c h r e ib e r , D ., a n d M c C le lla n d , J . L . ( 1 9 8 9 ) . F in it e - s t a t e a u t o m a t a a n d
| s im | p le r e c u r r e n | t n e t w o r k s . N | e u r a l C o m p | u t a t io n , 1 :3 7 2 { 3 | 8 1 . |     |
| ---- | -------------------- | --------------------- | ----------------- | --------------------------- | ----- | --- |
d e V r ie s , B . a n d P r in c ip e , J . C . ( 1 9 9 1 ) . A t h e o r y fo r n e u r a l n e t w o r k s w it h t im e d e la y s . I n
L ip p m a n n , R . P ., M o o d y , J . E ., a n d T o u r e t z k y , D . S ., e d it o r s , A d v a n c e s in N e u r a l I n fo r m a t io n
| P r o | c e s s in g S y s t | e m s 3 , p a g e s | 1 6 2 { 1 6 8 . S a | n M a t e o , C A : M | o r g a n K a u fm | a n n . |
| ----- | -------------------- | ------------------- | ------------------- | --------------------- | ------------------ | ------- |
D o y a , K . ( 1 9 9 2 ) . B ifu r c a t io n s in t h e le a r n in g o f r e c u r r e n t n e u r a l n e t w o r k s . I n P r o c e e d in g s o f 1 9 9 2
I E E E I n t e r n a t io n a l S y m p o s iu m o n C ir c u it s a n d S y s t e m s , p a g e s 2 7 7 7 { 2 7 8 0 .
D o y a , K . a n d Y o s h iz a w a , S . ( 1 9 8 9 ) . A d a p t iv e n e u r a l o s c illa t o r u s in g c o n t in u o u s - t im e b a c k -
| p r o | p a g a t io n le a | r n in g . N e u r a | l N e t w o r k s , | 2 :3 7 5 { 3 8 5 . |     |     |
| ----- | ------------------- | -------------------- | ------------------- | ------------------ | --- | --- |
E lm a n , J . L . ( 1 9 8 8 ) . F in d in g s t r u c t u r e in t im e . T e c h n ic a l R e p o r t C R L T e c h n ic a l R e p o r t 8 8 0 1 ,
| C e n | t e r fo r R e s e | a r c h in L a n g | u a g e , U n iv e r | s it y o f C a lifo r n ia | , S a n D ie g | o . |
| ----- | ------------------ | ------------------ | -------------------- | -------------------------- | -------------- | --- |
F a h lm a n , S . E . ( 1 9 9 1 ) . T h e r e c u r r e n t c a s c a d e - c o r r e la t io n le a r n in g a lg o r it h m . I n L ip p m a n n , R . P .,
M o o d y , J . E ., a n d T o u r e t z k y , D . S ., e d it o r s , A d v a n c e s in N e u r a l I n fo r m a t io n P r o c e s s in g
| S y s | t e m s 3 , p a g e | s 1 9 0 { 1 9 6 . S | a n M a t e o , C | A : M o r g a n K a u | fm a n n . |     |
| ----- | ------------------- | ------------------- | ----------------- | --------------------- | ---------- | --- |
H o c h r e it e r , J . ( 1 9 9 1 ) . U n t e r s u c h u n g e n z u d y n a m is c h e n n e u r o n a le n N e t z e n . D ip lo m a t h e -
s is , I n s t it u t f (cid:127)u r I n fo r m a t ik , L e h r s t u h l P r o f. B r a u e r , T e c h n is c h e U n iv e r s it (cid:127)a t M (cid:127)u n c h e n . S e e
| w w | w 7 .in fo r m a t | ik .t u - m u e n c h | e n .d e / ~ h o c h | r e it . |     |     |
| --- | ------------------ | --------------------- | -------------------- | -------- | --- | --- |
3 0

H o c h r e it e r , S . a n d S c h m id h u b e r , J . ( 1 9 9 5 ) . L o n g s h o r t - t e r m m e m o r y . T e c h n ic a l R e p o r t F K I - 2 0 7 -
| 9 5 , F a k | u lt (cid:127)a t f (cid:127)u r I n fo | r m a t ik , T e | c h n is c h e U n | iv e r s it (cid:127)a t M (cid:127)u | n c h e n . |     |
| ----------- | --------------------------------------- | ---------------- | ------------------ | ------------------------------------- | ----------- | --- |
H o c h r e it e r , S . a n d S c h m id h u b e r , J . ( 1 9 9 6 ) . B r id g in g lo n g t im e la g s b y w e ig h t g u e s s in g a n d \ L o n g
S h o r t - T e r m M e m o r y " . I n S ilv a , F . L ., P r in c ip e , J . C ., a n d A lm e id a , L . B ., e d it o r s , S p a -
t io t e m p o r a l m o d e ls in b io lo g ic a l a n d a r t i(cid:12) c ia l s y s t e m s , p a g e s 6 5 { 7 2 . I O S P r e s s , A m s t e r d a m ,
N e t h e r la n d s . S e r ie : F r o n t ie r s in A r t i(cid:12) c ia l I n t e llig e n c e a n d A p p lic a t io n s , V o lu m e 3 7 .
H o c h r e it e r , S . a n d S c h m id h u b e r , J . ( 1 9 9 7 ) . L S T M c a n s o lv e h a r d lo n g t im e la g p r o b le m s . I n
A d v a n c e s in N e u r a l I n fo r m a t io n P r o c e s s in g S y s t e m s 9 . M I T P r e s s , C a m b r id g e M A . P r e s e n t e d
| a t N I P S | 9 6 . |     |     |     |     |     |
| ----------- | ----- | --- | --- | --- | --- | --- |
L a n g , K ., W a ib e l, A ., a n d H in t o n , G . E . ( 1 9 9 0 ) . A t im e - d e la y n e u r a l n e t w o r k a r c h it e c t u r e fo r
| is o la t e d | w o r d r e c o g | n it io n . N e u r | a l N e t w o r k s | , 3 :2 3 { 4 3 . |     |     |
| ------------- | ----------------- | ------------------- | ------------------- | ---------------- | --- | --- |
M ille r , C . B . a n d G ile s , C . L . ( 1 9 9 3 ) . E x p e r im e n t a l c o m p a r is o n o f t h e e (cid:11) e c t o f o r d e r in r e c u r r e n t
n e u r a l n e t w o r k s . I n t e r n a t io n a l J o u r n a l o f P a t t e r n R e c o g n it io n a n d A r t i(cid:12) c ia l I n t e llig e n c e ,
| 7 ( 4 ) :8 4 | 9 { 8 7 2 . |     |     |     |     |     |
| ------------ | ----------- | --- | --- | --- | --- | --- |
M o z e r , M . C . ( 1 9 8 9 ) . A fo c u s e d b a c k - p r o p a g a t io n a lg o r it h m fo r t e m p o r a l s e q u e n c e r e c o g n it io n .
| C o m p le | x S y s t e m s , 3 | :3 4 9 { 3 8 1 . |     |     |     |     |
| ---------- | ------------------- | ---------------- | --- | --- | --- | --- |
M o z e r , M . C . ( 1 9 9 2 ) . I n d u c t io n o f m u lt is c a le t e m p o r a l s t r u c t u r e . I n L ip p m a n , D . S ., M o o d y ,
J . E ., a n d T o u r e t z k y , D . S ., e d it o r s , A d v a n c e s in N e u r a l I n fo r m a t io n P r o c e s s in g S y s t e m s 4 ,
| p a g e s 2 | 7 5 { 2 8 2 . S a n | M a t e o , C A | : M o r g a n K | a u fm a n n . |     |     |
| ----------- | ------------------- | --------------- | --------------- | -------------- | --- | --- |
P e a r lm u t t e r , B . A . ( 1 9 8 9 ) . L e a r n in g s t a t e s p a c e t r a je c t o r ie s in r e c u r r e n t n e u r a l n e t w o r k s . N e u r a l
| C o m p u | t a t io n , 1 ( 2 ) :2 | 6 3 { 2 6 9 . |     |     |     |     |
| --------- | ----------------------- | ------------- | --- | --- | --- | --- |
P e a r lm u t t e r , B . A . ( 1 9 9 5 ) . G r a d ie n t c a lc u la t io n s fo r d y n a m ic r e c u r r e n t n e u r a l n e t w o r k s : A s u r v e y .
| I E E E T | r a n s a c t io n s | o n N e u r a l N | e t w o r k s , 6 ( | 5 ) :1 2 1 2 { 1 2 2 | 8 . |     |
| --------- | -------------------- | ----------------- | ------------------- | -------------------- | --- | --- |
P in e d a , F . J . ( 1 9 8 7 ) . G e n e r a liz a t io n o f b a c k - p r o p a g a t io n t o r e c u r r e n t n e u r a l n e t w o r k s . P h y s ic a l
| R e v ie w | L e t t e r s , 1 9 ( | 5 9 ) :2 2 2 9 { 2 2 | 3 2 . |     |     |     |
| ---------- | --------------------- | -------------------- | ----- | --- | --- | --- |
P in e d a , F . J . ( 1 9 8 8 ) . D y n a m ic s a n d a r c h it e c t u r e fo r n e u r a l c o m p u t a t io n . J o u r n a l o f C o m p le x it y ,
| 4 :2 1 6 { 2 | 4 5 . |     |     |     |     |     |
| ------------ | ----- | --- | --- | --- | --- | --- |
P la t e , T . A . ( 1 9 9 3 ) . H o lo g r a p h ic r e c u r r e n t n e t w o r k s . I n S . J . H a n s o n , J . D . C . a n d G ile s , C . L .,
e d it o r s , A d v a n c e s in N e u r a l I n fo r m a t io n P r o c e s s in g S y s t e m s 5 , p a g e s 3 4 { 4 1 . S a n M a t e o , C A :
| M o r g a n | K a u fm a n n . |     |     |     |     |     |
| ----------- | ---------------- | --- | --- | --- | --- | --- |
P o lla c k , J . B . ( 1 9 9 1 ) . L a n g u a g e in d u c t io n b y p h a s e t r a n s it io n in d y n a m ic a l r e c o g n iz e r s . I n
L ip p m a n n , R . P ., M o o d y , J . E ., a n d T o u r e t z k y , D . S ., e d it o r s , A d v a n c e s in N e u r a l I n fo r m a t io n
| P r o c e s s | in g S y s t e m s | 3 , p a g e s 6 1 | 9 { 6 2 6 . S a n M | a t e o , C A : | M o r g a n K a | u fm a n n . |
| ------------- | ------------------ | ----------------- | ------------------- | --------------- | --------------- | ------------ |
P u s k o r iu s , G . V . a n d F e ld k a m p , L . A . ( 1 9 9 4 ) . N e u r o c o n t r o l o f n o n lin e a r d y n a m ic a l s y s t e m s w it h
K a lm a n (cid:12) lt e r t r a in e d r e c u r r e n t n e t w o r k s . I E E E T r a n s a c t io n s o n N e u r a l N e t w o r k s , 5 ( 2 ) :2 7 9 {
2 9 7 .
R in g , M . B . ( 1 9 9 3 ) . L e a r n in g s e q u e n t ia l t a s k s b y in c r e m e n t a lly a d d in g h ig h e r o r d e r s . I n S . J . H a n -
s o n , J . D . C . a n d G ile s , C . L ., e d it o r s , A d v a n c e s in N e u r a l I n fo r m a t io n P r o c e s s in g S y s t e m s
| 5 , p a g e | s 1 1 5 { 1 2 2 . M | o r g a n K a u fm | a n n . |     |     |     |
| ----------- | ------------------- | ------------------ | ------- | --- | --- | --- |
R o b in s o n , A . J . a n d F a lls id e , F . ( 1 9 8 7 ) . T h e u t ilit y d r iv e n d y n a m ic e r r o r p r o p a g a t io n n e t w o r k .
T e c h n ic a l R e p o r t C U E D / F - I N F E N G / T R .1 , C a m b r id g e U n iv e r s it y E n g in e e r in g D e p a r t m e n t .
S c h m id h u b e r , J . ( 1 9 8 9 ) . T h e N e u r a l B u c k e t B r ig a d e : A lo c a l le a r n in g a lg o r it h m fo r d y n a m ic
| fe e d fo r w | a r d a n d r e c | u r r e n t n e t w | o r k s . C o n n e | c t io n S c ie n | c e , 1 ( 4 ) :4 0 3 { | 4 1 2 . |
| ------------- | ----------------- | ------------------- | ------------------- | ----------------- | ---------------------- | ------- |
3 1

3
S c h m id h u b e r , J . ( 1 9 9 2 a ) . A (cid:12) x e d s iz e s t o r a g e O ( n ) t im e c o m p le x it y le a r n in g a lg o r it h m fo r fu lly
r e c u r r e n t c o n t in u a lly r u n n in g n e t w o r k s . N e u r a l C o m p u t a t io n , 4 ( 2 ) :2 4 3 { 2 4 8 .
S c h m id h u b e r , J . ( 1 9 9 2 b ) . L e a r n in g c o m p le x , e x t e n d e d s e q u e n c e s u s in g t h e p r in c ip le o f h is t o r y
| c o m p r e | s s io n . N e u r a | l C o m p u t a t | io n , 4 ( 2 ) :2 3 4 | { 2 4 2 . |     |
| ----------- | -------------------- | ----------------- | --------------------- | --------- | --- |
S c h m id h u b e r , J . ( 1 9 9 2 c ) . L e a r n in g u n a m b ig u o u s r e d u c e d s e q u e n c e d e s c r ip t io n s . I n M o o d y , J . E .,
H a n s o n , S . J ., a n d L ip p m a n , R . P ., e d it o r s , A d v a n c e s in N e u r a l I n fo r m a t io n P r o c e s s in g S y s -
| t e m s 4 , | p a g e s 2 9 1 { | 2 9 8 . S a n M a | t e o , C A : M | o r g a n K a u fm | a n n . |
| ----------- | ----------------- | ----------------- | --------------- | ------------------ | ------- |
S c h m id h u b e r , J . ( 1 9 9 3 ) . N e t z w e r k a r c h it e k t u r e n , Z ie lfu n k t io n e n u n d K e t t e n r e g e l. H a b ilit a t io n s -
| s c h r ift , | I n s t it u t f (cid:127)u r | I n fo r m a t ik , | T e c h n is c h e | U n iv e r s it (cid:127)a t M | (cid:127)u n c h e n . |
| ------------- | ----------------------------- | ------------------- | ------------------ | ------------------------------ | ---------------------- |
S c h m id h u b e r , J . a n d H o c h r e it e r , S . ( 1 9 9 6 ) . G u e s s in g c a n o u t p e r fo r m m a n y lo n g t im e la g a lg o -
| r it h m s . | T e c h n ic a l R | e p o r t I D S I | A - 1 9 - 9 6 , I D S | I A . |     |
| ------------ | ------------------ | ----------------- | --------------------- | ----- | --- |
S ilv a , G . X ., A m a r a l, J . D ., L a n g lo is , T ., a n d A lm e id a , L . B . ( 1 9 9 6 ) . F a s t e r t r a in in g o f r e c u r r e n t
n e t w o r k s . I n S ilv a , F . L ., P r in c ip e , J . C ., a n d A lm e id a , L . B ., e d it o r s , S p a t io t e m p o r a l m o d e ls
in b io lo g ic a l a n d a r t i(cid:12) c ia l s y s t e m s , p a g e s 1 6 8 { 1 7 5 . I O S P r e s s , A m s t e r d a m , N e t h e r la n d s . S e r ie :
| F r o n t ie | r s in A r t i(cid:12) c | ia l I n t e llig e n | c e a n d A p p | lic a t io n s , V o lu | m e 3 7 . |
| ------------ | ------------------------ | --------------------- | --------------- | ----------------------- | --------- |
S m it h , A . W . a n d Z ip s e r , D . ( 1 9 8 9 ) . L e a r n in g s e q u e n t ia l s t r u c t u r e s w it h t h e r e a l- t im e r e c u r r e n t
le a r n in g a lg o r it h m . I n t e r n a t io n a l J o u r n a l o f N e u r a l S y s t e m s , 1 ( 2 ) :1 2 5 { 1 3 1 .
S u n , G ., C h e n , H ., a n d L e e , Y . ( 1 9 9 3 ) . T im e w a r p in g in v a r ia n t n e u r a l n e t w o r k s . I n S . J . H a n s o n ,
J . D . C . a n d G ile s , C . L ., e d it o r s , A d v a n c e s in N e u r a l I n fo r m a t io n P r o c e s s in g S y s t e m s 5 ,
| p a g e s 1 | 8 0 { 1 8 7 . S a n | M a t e o , C A | : M o r g a n K | a u fm a n n . |     |
| ----------- | ------------------- | --------------- | --------------- | -------------- | --- |
W a t r o u s , R . L . a n d K u h n , G . M . ( 1 9 9 2 ) . I n d u c t io n o f (cid:12) n it e - s t a t e la n g u a g e s u s in g s e c o n d - o r d e r
| r e c u r r e | n t n e t w o r k s | . N e u r a l C o | m p u t a t io n , 4 | :4 0 6 { 4 1 4 . |     |
| ------------- | ------------------- | ----------------- | -------------------- | ---------------- | --- |
W e r b o s , P . J . ( 1 9 8 8 ) . G e n e r a liz a t io n o f b a c k p r o p a g a t io n w it h a p p lic a t io n t o a r e c u r r e n t g a s m a r k e t
| m o d e l. | N e u r a l N e t w | o r k s , 1 . |     |     |     |
| ---------- | ------------------- | ------------- | --- | --- | --- |
W illia m s , R . J . ( 1 9 8 9 ) . C o m p le x it y o f e x a c t g r a d ie n t c o m p u t a t io n a lg o r it h m s fo r r e c u r r e n t n e u r a l
n e t w o r k s . T e c h n ic a l R e p o r t T e c h n ic a l R e p o r t N U - C C S - 8 9 - 2 7 , B o s t o n : N o r t h e a s t e r n U n iv e r -
| s it y , C o | lle g e o f C o m | p u t e r S c ie n | c e . |     |     |
| ------------ | ----------------- | ------------------ | ----- | --- | --- |
W illia m s , R . J . a n d P e n g , J . ( 1 9 9 0 ) . A n e (cid:14) c ie n t g r a d ie n t - b a s e d a lg o r it h m fo r o n - lin e t r a in in g o f
| r e c u r r e | n t n e t w o r k t | r a je c t o r ie s . | N e u r a l C o m | p u t a t io n , 4 :4 | 9 1 { 5 0 1 . |
| ------------- | ------------------- | --------------------- | ----------------- | --------------------- | ------------- |
W illia m s , R . J . a n d Z ip s e r , D . ( 1 9 9 2 ) . G r a d ie n t - b a s e d le a r n in g a lg o r it h m s fo r r e c u r r e n t n e t w o r k s
a n d t h e ir c o m p u t a t io n a l c o m p le x it y . I n B a c k - p r o p a g a t io n : T h e o r y , A r c h it e c t u r e s a n d A p p li-
| c a t io n s | . H ills d a le , N | J : E r lb a u m | .   |     |     |
| ------------ | ------------------- | ---------------- | --- | --- | --- |
3 2
