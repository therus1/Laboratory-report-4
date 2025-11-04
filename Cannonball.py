from math import sin, cos, radians


def main():
    angle = float(input("Enter the launch angle in degrees: "))
    vel = float(input("Enter the initial velocity in meters/sec: "))
    h0 = float(input("Enter the initial height in meters: "))
    time = float(
        input("Enter the time interval between position calculations: "))

    theta = radians(angle)

    xpos = 0
    ypos = h0
    xvel = vel * cos(theta)
    yvel = vel * sin(theta)
    max_height = ypos
    while ypos >= 0.0:

        xpos = xpos + time * xvel
        yvel1 = yvel - time * 9.8
        ypos = ypos + time * (yvel + yvel1) / 2.0
        yvel = yvel1

        if ypos > max_height:
            max_height = ypos

    new_max_height = h0 + (vel * sin(theta))**2 / (2 * 9.8)

    print(("\nDistance traveled: {0:0.1f} meters".format(xpos)))
    print(f'Max height: {new_max_height:.2f}')


main()
