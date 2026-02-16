import math
import sys


def normal_pdf(x, mean, std):
    """Probability density function of the normal distribution."""
    return (1 / (std * math.sqrt(2 * math.pi))) * math.exp(-0.5 * ((x - mean) / std) ** 2)


def normal_cdf(x, mean, std):
    """Cumulative distribution function using the error function."""
    return 0.5 * (1 + math.erf((x - mean) / (std * math.sqrt(2))))


def main():
    if len(sys.argv) != 4:
        print(f"Usage: python {sys.argv[0]} <mean> <volatility> <value>")
        sys.exit(1)

    mean = float(sys.argv[1])
    vol = float(sys.argv[2])
    value = float(sys.argv[3])

    pdf = normal_pdf(value, mean, vol)
    cdf = normal_cdf(value, mean, vol)

    print(f"Mean:       {mean}")
    print(f"Volatility: {vol}")
    print(f"Value:      {value}")
    print(f"PDF (density at value):        {pdf:.8f}")
    print(f"CDF (P(X <= value)):           {cdf:.8f}")
    print(f"Upper tail (P(X > value)):     {1 - cdf:.8f}")


if __name__ == "__main__":
    main()
