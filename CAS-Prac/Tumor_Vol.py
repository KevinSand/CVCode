import sympy as sp

def calculate_tumor_volume(m_val, n_val):
    # Define symbols for spherical coordinates and constants
    theta, phi = sp.symbols('theta phi')
    m, n = sp.symbols('m n')

    # The surface equation: rho = 1 + 1/5 * sin(m*theta) * sin(n*phi)
    rho = 1 + (sp.Integer(1)/5) * sp.sin(m * theta) * sp.sin(n * phi)

    # Volume formula in spherical coordinates: 
    # V = ∫∫∫ rho^2 * sin(phi) d_rho d_theta d_phi
    # After integrating d_rho, we get (rho^3 / 3) * sin(phi)
    integrand = (rho**3 / 3) * sp.sin(phi)

    print(f"Calculating volume for m={m_val}, n={n_val}...")

    # Substitute the values for m and n
    expr = integrand.subs({m: m_val, n: n_val})

    # Perform the double integration
    # theta goes from 0 to 2*pi, phi goes from 0 to pi
    volume = sp.integrate(expr, (theta, 0, 2*sp.pi), (phi, 0, sp.pi))

    return volume

# Execute the function
result = calculate_tumor_volume(6, 5)

print("-" * 30)
print(f"Exact Volume: {result}")
print(f"Decimal Approximation: {result.evalf():.4f}")
print("-" * 30)