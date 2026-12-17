import re


def is_route_palindrome(route):
    hubs = re.findall(r"[A-Za-z0-9]+", route.casefold())
    left, right = 0, len(hubs) - 1
    while left < right:
        if hubs[left] != hubs[right]:
            return False
        left += 1
        right -= 1
    return True


def main():
    routes = ["MUM-DEL-BLR-DEL-MUM", "mum > del > blr > del > MUM",
              "MUM,DEL,BLR,CHE", "MUM - DEL - del - mum",
              "BLR-CHE-blr", "DEL", "", "MUM-DEL-MUM-DEL"]
    for route in routes:
        print(f"{route!r:<35} -> {is_route_palindrome(route)}")
    print("Compare complete hub codes, ignoring separators and case.")
    print("O(n) parsing time, O(n) token storage; O(1) pointer space.")


if __name__ == "__main__":
    main()
