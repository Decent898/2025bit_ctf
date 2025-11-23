import sympy
from Crypto.Util.number import long_to_bytes, inverse
import math

# Data from secret.txt
N = 636585149594574746909030160182690866222909256464847291783000651837227921337237899651287943597773270944384034858925295744880727101606841413640006527614873110651410155893776548737823152943797884729130149758279127430044739254000426610922834573094957082589539445610828279428814524313491262061930512829074466232633130599104490893572093943832740301809630847541592548921200288222432789208650949937638303429456468889100192613859073752923812454212239908948930178355331390933536771065791817643978763045030833712326162883810638120029378337092938662174119747687899484603628344079493556601422498405360731958162719296160584042671057160241284852522913676264596201906163
C1 = 437018910555377754758713090674828434552623609418189605883878395265943244846522356956125593648928796885738904275195790322403904731577406221662800615649192135096594758567990700774710458621606544804995324319230202175408806666706760877979225732807083632781339065831416759856459922014414321419450650531126833451929640356477652908076978264462932182064696092260867124176080216707230318582489201642918604678896800531886883658762692711484113665211145799415150955794231203475326910050714552990789066306397500097510688331809380587538041735280652368532667434420432748055562621692991174851064017650989088686897296287498777228019985869798956067763811879178829955994366
C2 = 423775156887345771483214073174563566225971899378137973113300330050744806291600501030439300493007373439572486576854900377183900568124875648580405117900334763550734704850545525195312282286018918692626766754698715797675242649987830123254075074849260132465272799050535715612790905925076809808368519625239911812635174499655330946748878170282554491220873730105594218997553839772828068688676446878747560971142890996647615848402287281884093406826017411838889609249863677317852336524497456996075022130956047060027503791571428645322713377816344348903224059331111656623916885513248288451490721944450552506300046606050837515709217964541177043512544147327439793371612
e = 0x10001

# 1. Factorize N
# Since p and q are close (nextprime), we can use Fermat factorization or just sqrt
print("Factorizing N...")
approx_p = math.isqrt(N)
# Try to find a factor near sqrt(N)
# Since p < q and they are nextprime to each other, p < sqrt(N) < q
# We can search upwards from sqrt(N) to find q
q_candidate = sympy.nextprime(approx_p)
if N % q_candidate == 0:
    q = q_candidate
    p = N // q
else:
    # Maybe p is just below sqrt(N)
    p_candidate = sympy.prevprime(approx_p)
    if N % p_candidate == 0:
        p = p_candidate
        q = N // p
    else:
        # Search a bit more range just in case
        curr = approx_p
        found = False
        # Search upwards for q
        for _ in range(1000):
            curr = sympy.nextprime(curr)
            if N % curr == 0:
                q = curr
                p = N // q
                found = True
                break
        
        if not found:
            # Search downwards for p
            curr = approx_p
            for _ in range(1000):
                curr = sympy.prevprime(curr)
                if N % curr == 0:
                    p = curr
                    q = N // p
                    found = True
                    break
                    
        if not found:
            print("Failed to factor N with simple nextprime search.")
            exit(1)

print(f"Found p: {p}")
print(f"Found q: {q}")

# 2. Calculate private key d
phi = (p - 1) * (q - 1)
d = inverse(e, phi)

# 3. Decrypt M1 and M2
# M1 = F1 + F2
# M2 = F1^3 + F2^3
M1 = pow(C1, d, N)
M2 = pow(C2, d, N)

print(f"M1 (F1+F2): {M1}")
print(f"M2 (F1^3+F2^3): {M2}")

# 4. Solve for F1, F2
# x^3 + y^3 = (x+y)(x^2 - xy + y^2) = (x+y)((x+y)^2 - 3xy)
# M2 = M1 * (M1^2 - 3xy)
# M2 / M1 = M1^2 - 3xy
# 3xy = M1^2 - M2 / M1
# xy = (M1^2 - M2 / M1) // 3

if M2 % M1 != 0:
    print("Error: M1 does not divide M2")
    # This might happen if M1 or M2 were reduced modulo N during encryption but they shouldn't be larger than N?
    # encrypt.py asserts c2 < N. c2 is the plaintext message for the second encryption.
    # Wait, c2 = pow(F1, 3) + pow(F2, 3).
    # The assertion assert(c2 < N) ensures no modulo reduction happened during the calculation of the message itself.
    # So M2 should be exactly F1^3 + F2^3.
    pass

val = (M1**2 - M2 // M1)
if val % 3 != 0:
    print("Error: 3 does not divide the expression for 3xy")

XY = val // 3

# Now we have x+y = M1 and xy = XY
# t^2 - (x+y)t + xy = 0
# t^2 - M1*t + XY = 0
# Discriminant D = M1^2 - 4*XY
D = M1**2 - 4*XY
if D < 0:
    print("Discriminant is negative")
    exit(1)

sqrt_D = math.isqrt(D)
if sqrt_D**2 != D:
    print("Discriminant is not a perfect square")
    exit(1)

x = (M1 + sqrt_D) // 2
y = (M1 - sqrt_D) // 2

print(f"F1 candidate: {x}")
print(f"F2 candidate: {y}")

# 5. Convert to bytes
try:
    f1_bytes = long_to_bytes(x)
    f2_bytes = long_to_bytes(y)
    print(f"F1 bytes: {f1_bytes}")
    print(f"F2 bytes: {f2_bytes}")
    
    # Try both orders
    flag_cand1 = f1_bytes + f2_bytes
    flag_cand2 = f2_bytes + f1_bytes
    
    print(f"Flag candidate 1: {flag_cand1}")
    print(f"Flag candidate 2: {flag_cand2}")
except Exception as e:
    print(f"Error converting to bytes: {e}")
