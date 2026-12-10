//! Crate de prueba del entorno: álgebra lineal y color.

use nalgebra::{Matrix3, Vector3};
use palette::{IntoColor, Lab, Srgb, white_point::D65};
use rayon::prelude::*;

/// Resuelve A x = b por descomposición LU (sin invertir A).
pub fn solve3(a: Matrix3<f64>, b: Vector3<f64>) -> Option<Vector3<f64>> {
    a.lu().solve(&b)
}

/// Convierte un color sRGB (0..1, codificado con gamma) a CIELAB D65.
/// `palette` linealiza el sRGB antes de pasar a XYZ.
pub fn srgb_to_lab(r: f64, g: f64, b: f64) -> Lab<D65, f64> {
    Srgb::new(r, g, b).into_linear::<f64>().into_color()
}

/// Suma de cuadrados en paralelo con rayon (sanity check de rayon).
pub fn par_sum_sq(v: &ndarray::Array1<f64>) -> f64 {
    v.as_slice().unwrap().par_iter().map(|x| x * x).sum()
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn sistema_lineal_3x3() {
        // 2x + y - z = 8 ; -3x - y + 2z = -11 ; -2x + y + 2z = -3  =>  (2, 3, -1)
        let a = Matrix3::new(2.0, 1.0, -1.0, -3.0, -1.0, 2.0, -2.0, 1.0, 2.0);
        let b = Vector3::new(8.0, -11.0, -3.0);
        let x = solve3(a, b).expect("matriz singular");
        assert!((x - Vector3::new(2.0, 3.0, -1.0)).norm() < 1e-12);
    }

    #[test]
    fn blanco_d65_a_lab() {
        let lab = srgb_to_lab(1.0, 1.0, 1.0);
        assert!((lab.l - 100.0).abs() < 1e-6, "L*={}", lab.l);
        // palette usa constantes sRGB/D65 redondeadas a 4 decimales: a*, b* ~ 1e-5.
        assert!(
            lab.a.abs() < 1e-4 && lab.b.abs() < 1e-4,
            "a*={} b*={}",
            lab.a,
            lab.b
        );
    }

    #[test]
    fn rayon_ndarray() {
        let v = ndarray::Array1::from_iter((1..=100).map(|i| i as f64));
        assert_eq!(par_sum_sq(&v), 338_350.0);
    }
}
