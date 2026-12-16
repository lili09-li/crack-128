import os
from itertools import accumulate
from math import cbrt, gcd, isqrt

# Product of the primes up to 1000 / up to 10000: one gcd against either
# finds every small prime factor at once (the gcd runs in C).
P1000 = 0xbe0f0c31d0243c3e18b15e7eb8fd4a97f3ae4a5a61753efe596658ed204dbc89152cce4f6d45ff31e75e47af0d9ee0769cc2359ed51b3d07670fa3841bfb1ab25c81a32286bc76a00d1099cda6579441ac501c02fc26f0af5f8cc3be08a0bf94463ca1907448cce8674a9e295c0ae0e69e87c82733ac3152cbb92ef1bcbd031323b19855bf71377f659746fb77fab5061f6f26bf8cac3eb81bfac313af73f48414820594f2bbfa1772ed42696
P10000 = 0x1dcf29f2b1860c4bea4dfa821fc7e38f0beed4d59b3408ff58c66bb21b2c758c7f7e2075a5011bd8244e7e056f5a74c244cbbd11a995980395503d3b2f143911e6c9573e8c385322a64ba44059905202ab85661ec426b084b4353d3f9cd3f69d5039256a9e18dd4ee79144d354c0f3552577defab15b11ab1b1b1b2e354d97d433ef6b5b658a6f67093fe0d07594b978c0a3feb900816da9117b72fcf798114365311acba13bd5e3b4b0727bb0b1af41cae11777e2dd1999fda0e9963a42a43566e4e51988673942a699a1d28f910c105b2e8554da9a54a07bc691fc5a5a073dee773d30645958644cc509ba78c6f3ecc4214e6871728f26ba5f9815d57acac2ea80c90ddcb85a7623dcfb9de3f86f52a254fcc35bc590b60d7b7c042fc18d706124b19e9ce36350140758df8781b499fa96fb415fa9bb07d3bb3f9f403bf615a9b872b25648d19cdea9fc929d9f4a56914496d5c8629c969b468e8ac6d196fcfe1286f8877afd579d6aa3a4f8cf056a8158753578a21a49a4af92df820233831b6fe2b14e765c863c0de31f7f9343bc80c8c4a2f0b81c8d1a0f300c3b2cb1e60771d93a6066a3e953afe74c13e2bce8c81a90e26f8c02fd62e97cb6d6aee8368a0160cc430d4f06ad38f72d213b2d0571f6b6d0536de7c96906784213ccc29fd7f66c09518def64216d08aa9233495148ec6aa35d6be8e03dae39a7cbc3fdf18dad8254f0e30c3c6bd950e1348ca870d0892f3307a1ebd0bf5203f1408327e7ac7ef60e9eafb6b06c4049f76028af618d0996c27d24bff070059ea2601751ef26219e6692754d23f8a2689bfc16b49ac73b5cdbc3a7e5b75f0b035b187541f960b0362196b2d4087b8d2dad1210b042abdc00c098274ef91e3061c78af54081c6d619515c68e0f1db37ecdaba44b6a8381014f7b9dd2215c907a2428e85fe558f8a88a4bd8a89ca70398cc1192326717eb51056b18c4e6b1136a5e439e1e160e8138326d57608edae1d3625d80a4f66848b71a7f54c626efd2a725aaa977fb6d597c563901bcb577bca18f7521f96cf30343e46cd0e98f561d17981117223dd110136530b3c1676cf144ad6e70dcf14cc1c5ff8b89978b54d394d77e42d8301415c650c53d7d897488d5364dfdae96a73907dcaa3650b36e75f6932f9b674202ea6a6ab3cc40e883aea56d4dcd31d5ee368da9bca70b27d1b94ede3971c446950bf80e6504a9de7dd826f6d2be7c121910724fbc8ece9633bb916252089ce7201db5ba954623ecdab08ddf5e9950544514254918dc2a49c567b42db698ea7c2494e1b321851eac1618642d5d02d54729393824355f2b44193ff173ebd181ebae4646d033a00ce65fcadaefee0d621ea9af6d0ee374bed57d3c2924b8887008a4d4b04890079044cb932dce5b079845f2d6e9a3ecdc42602d5a25ce9268b32c8541fa322a8d8bf5a76795a72f29b8dd9d34b0c0cee332ac9115831264b59dbbd32a087df61f085f4cfad765341410e11d5bce76a4430a6a789facc1bfb46dc5412e1fad589c491e0ba4be2f295685af2afcd6d8d49f804aa8bb585dc3d34da2f9d5857134567438d0ab4e62f254c40eab21274931344e6d31c608a4060ef2b6da6e0966ff163b5d26f1f69bea023ac2c1607879baddb116e92ea6cd4ff9376b42ff09c3110f8f7893eb5def1e9cfa8e688070c78178fdb719774d00287afb693ac06596162b41a5bec947ebb13fe1f54fa2c8212d73b46ec39987fa5269a2ce5132fc10a42a75c799499c9590503c00939c305f3fa0e744071dfad63e01c66ee82921f91dd0abaa60bb95507ce8b777053578f392b02d4f8bea970907ab229152dc98112840808c16a27140cb2dc9544ea2fc015c6e99c3fe31b76a218932958fff4e35df3590fb4086ce054c212a4c4f521428fc79b877268490dd1b5f833561ecd9b623723d4f30b488bd1908e81cf571484d7e9c28c472c15d8144efe1332c5beb3f5e10d573e8c0fd15ea1fde15f728ff39f92af4c6e56520f5d45cff480f07b430574813a8cab73d8608a962a8b48e71bc6a0059cff41f1438524da8beb07b0ed4e07ab32e3b00f362d2991f6b7db8c6029f07bb62728391310bb906e2feff20b67612c444f1ec641f42477d4f12a3f87042f00262ef637a96c465c1d32951cf44349a794f66395ebcbc46ec40381f8f3a8605741f3c7849d469e51983a9d09e9dca379d7f4105abb2906342d3fbb7b3a68fa4d6db0ff83efac965af7720b7949c3eb52dd2654165f1430955a0f540dc7b79d3dc2112af74004a7a856ee3d854446f3a4d594ec22486745cd1fbc9f4e36827b491bd9452971d780dc37a8590f2efb03619f7df79497aeb8ef8d1d7af0f576758004d9aa573a5d6571a57097741d4e552c46dec2a4ef0660b7471957fc4da8a780ab3e401eeac9e79a4ef2f72098f16129affdd72db08e38af3a2ee0fcca56242b11d5cf8a76bc1b9ac4c518dde57fb8c53680e0099eb459196197104a4d2649ecf35166
# Gaps between successive primes up to 10000, one byte each.
_GAPS = "01020204020402040602060402040606020604020604060804020402040e0406020a020606040606020a0204020c0c04020406020a060606020604020a0e0402040e060a02040608060604060804080a020a02060406080402040c08040804060c0212060a060602060a060602060604020c0a02040606020c0406080a080a0806060408060408040e0a0c020a0204020a0e0402040e0402041404080a080406060e04060608060c0406020a02060a020a020612040204060608060616020a080a0606080c04060602060c0a1202040602060402040c020622060608120a0e04020406080402060c0a02040204060c0c080c060406080408040e040602040602060a140604021804020a0c020a08060606120604020c0a0c08100e06040204020a0c0606120210021606080604020408060a020a0e0a060c0204020a0c0210020604020a08121804060810020408100204080606040c021606020604060e0604020604060c06060e04060c0806041a120a0804060206160c021008040c0e0a020408060604020406080402060a020a08040e0a0c02060402100e040608060412080a0606080a0c0e040606021c020a08040e04080c060c0406140a02101a04020c06040c06080408160204020c1c020606060406020c040c020a02100210061410080402040216080c060a02040602060a020c0a020a0e060406080606100c02040e0604080a0806061606020a0e040612020a0e04020a0e0408120406020406020c0414160c02040606020616020610060c02060c100204060e040212180a06020a020a020a06020a020a06081e0a020a08060a12060c0c02120604060612020a0e0604020418020c061008060612100204060206060a060c0c1202060412081804020406020c040e1e0a060c0e060a0c02040608060a02040e06060406020a02100c081204060c020606061c060e04080a080c12040204180c06021006060e0a0e041e060606080604020c06040206160602041202040c0206041a060604080a20100206040204020a0e0604080a06140402061e04080a060608060c040602060406020a02100614040c0e1c06140412080604060e06060a020a0c080a020a080c0a18020408060408120a060602060a0c020a06060608060a06020606060a08180616021204080a1e081204020a0602060412080c121006020c060a020a02060a0e04180210020a020a1404020408100606020c100804061e020a02060406060806040c06080c040e0c0a18060c06021608120a060e0402060a080604061e0e0a020c0a0210021218120610120602120406020a080a0606080406020a020c040606020c040e120406140408060408040e06040e0c04021e041806060c0c0e0604020412060c0806040c020c1e100206160e060a0c060204080a0606180e0604080c120a020a0204061406040e0402040e060c180a06080a021e0406020c040e06220c08060a0204140a0810020a0e04020c06100608040804060806060c0604060608120414040c020a06020a0c020414061e0604080a0c06021c02060402100c02060a08180c061206040e06040c08060c04060c060c02101404020a1208040e04020616060e06060a06020a02040216020406060c060e0a0c060804240e0c060406020c060c10020a0816020c06040612020c06040c08060c04060c06020c0c040e061006020a081206"
_PRIMES = None


def _primes():
    global _PRIMES
    if _PRIMES is None:
        _PRIMES = list(accumulate(bytes.fromhex(_GAPS), initial=2))
    return _PRIMES


def _strip(n, g, out):
    """Remove from n every prime factor named by g (g | primorial)."""
    primes = _primes()
    while g > 1:
        for p in primes:
            if p * p > g:
                p = g
                break
            if g % p == 0:
                break
        while n % p == 0:
            out.append(p)
            n //= p
        while g % p == 0:
            g //= p
    return n


def is_prime(n):
    """Deterministic Miller-Rabin for n < 2**62 (n odd, no factor <= 1000)."""
    if n < 2152302898747:
        bases = (2, 3, 5, 7, 11)
    else:
        # Seven bases known to decide every n < 2**64.
        bases = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in bases:
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _backtrack(n, x, ys, steps):
    for _ in range(steps):
        ys = (ys * ys + 1) % n
        d = gcd(x - ys, n)
        if d > 1:
            return d
    return 1


def _sequential_rho(n):
    """Pollard-Brent with a fresh polynomial; fallback for unlucky walks."""
    if n % 2 == 0:
        return 2
    for c in (7, 11, 13, 17, 19, 23):
        y = 3
        r = 1
        while r <= 1 << 22:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            found = 1
            while k < r:
                ys = y
                batch = min(128, r - k)
                q = 1
                for _ in range(batch):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                if g > 1:
                    if g < n:
                        return g
                    # Redo this batch one step at a time.
                    yy = ys
                    for _ in range(batch):
                        yy = (yy * yy + c) % n
                        d = gcd(x - yy, n)
                        if d > 1:
                            found = d
                            break
                    if 1 < found < n:
                        return found
                    break
                k += batch
            else:
                r <<= 1
                continue
            break


def _packed_rho(ns):
    """One proper factor of each n in ns.

    The Brent walks for every n run at once as a single walk modulo
    M = prod(ns): reducing y modulo M reduces it modulo each n, so one
    big-integer iteration advances every walk (CRT packing).  When a
    batch gcd exposes a factor of some n, that n is projected out of M
    and the remaining walks continue where they were.
    """
    results = [None] * len(ns)
    active = list(range(len(ns)))
    mod = 1
    for n in ns:
        mod *= n
    y = 2
    r = 1
    while active:
        if r > 1 << 22:
            for i in active:
                results[i] = _sequential_rho(ns[i])
            break
        x = y
        # Advance r steps (no differences needed in this phase).
        steps = r
        while steps >= 8:
            y = (y * y + 1) % mod
            y = (y * y + 1) % mod
            y = (y * y + 1) % mod
            y = (y * y + 1) % mod
            y = (y * y + 1) % mod
            y = (y * y + 1) % mod
            y = (y * y + 1) % mod
            y = (y * y + 1) % mod
            steps -= 8
        while steps >= 4:
            y = (y * y + 1) % mod
            y = (y * y + 1) % mod
            y = (y * y + 1) % mod
            y = (y * y + 1) % mod
            steps -= 4
        while steps:
            y = (y * y + 1) % mod
            steps -= 1
        k = 0
        while k < r and active:
            ys = y
            batch = min(128, r - k)
            q = 1
            steps = batch
            while steps >= 4:
                y = (y * y + 1) % mod
                a = x - y
                y = (y * y + 1) % mod
                b = x - y
                y = (y * y + 1) % mod
                c = x - y
                y = (y * y + 1) % mod
                q = q * a * b * c * (x - y) % mod
                steps -= 4
            while steps:
                y = (y * y + 1) % mod
                q = q * (x - y) % mod
                steps -= 1
            g = gcd(q, mod)
            if g > 1:
                removed = []
                for i in active:
                    n = ns[i]
                    d = gcd(g, n)
                    if d == 1:
                        continue
                    if d == n:
                        d = _backtrack(n, x % n, ys % n, batch)
                    if 1 < d < n:
                        results[i] = d
                    else:
                        results[i] = _sequential_rho(n)
                    removed.append(i)
                if removed:
                    active = [i for i in active if results[i] is None]
                    if active:
                        for i in removed:
                            mod //= ns[i]
                        y %= mod
                        x %= mod
            k += batch
        r <<= 1
    return results


def factor_all(nums):
    """Prime factor list (unsorted) for each n in nums."""
    outs = [[] for _ in nums]
    work = [(n, out) for n, out in zip(nums, outs)]
    hard = []
    while True:
        while work:
            n, out = work.pop()
            g = gcd(n, P1000)
            if g > 1:
                n = _strip(n, g, out)
                if n == 1:
                    continue
            if is_prime(n):
                out.append(n)
                continue
            root = isqrt(n)
            if root * root == n:
                work.append((root, out))
                work.append((root, out))
                continue
            root = int(cbrt(n))
            while (root + 1) ** 3 <= n:
                root += 1
            while root ** 3 > n:
                root -= 1
            if root ** 3 == n:
                work.append((root, out))
                work.append((root, out))
                work.append((root, out))
                continue
            g = gcd(n, P10000)
            if g > 1:
                n = _strip(n, g, out)
                if n > 1:
                    work.append((n, out))
                continue
            hard.append((n, out))
        if not hard:
            return outs
        # Pack hard remainders into groups whose product stays near
        # 256 bits, largest first, and split each by one packed walk.
        hard.sort(key=lambda item: -item[0].bit_length())
        groups = []
        group = []
        bits = 0
        for item in hard:
            b = item[0].bit_length()
            if group and (bits + b > 264 or len(group) == 4):
                groups.append(group)
                group = []
                bits = 0
            group.append(item)
            bits += b
        if group:
            groups.append(group)
        hard = []
        for group in groups:
            factors = _packed_rho([n for n, _ in group])
            for (n, out), d in zip(group, factors):
                work.append((d, out))
                work.append((n // d, out))


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read().split()
    nums = list(map(int, data[1:]))
    unique = list(dict.fromkeys(nums))
    factored = factor_all(unique)
    lines = {}
    for n, out in zip(unique, factored):
        out.sort()
        lines[n] = " ".join(map(str, out))
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write("\n".join(lines[n] for n in nums) + "\n")


if __name__ == "__main__":
    main()
