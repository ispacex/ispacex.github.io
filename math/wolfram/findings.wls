#!/usr/bin/env wolframscript
(* Reproducers for https://ispacex.github.io/math/wolfram/
   Usage:  wolframscript -file findings.wls 3     (one finding, in a fresh kernel)
   Finding 11 does not stop by itself: be ready to kill the kernel, and watch its memory.
   Written for this page; MIT licence. *)

show[what_, value_] := Print[what, ": ", ToString[value, InputForm]];
SetOptions[$Output, PageWidth -> Infinity];

finding["1"] := Module[{z = 1.*^20 I},
  show["Gamma[2., z], z = 10^20 I", Gamma[2., z]];
  show["(1 + z) Exp[-z], the same function", (1 + z) Exp[-z]];
  Do[With[{g = Gamma[2.5, 10.^k I], h = N[Gamma[5/2, 10^k I], 17]},
    show["relative error of Gamma[2.5, 10.^" <> ToString[k] <> " I]", N[Abs[g/h - 1], 3]]],
   {k, {2, 5, 8, 11, 14, 17, 20}}];
  Do[show["Gamma[2.5, " <> ToString[a] <> ". + 10.^20 I]", Gamma[2.5, N[a] + 1.*^20 I]];
   show["   at 17 digits", N[Gamma[5/2, a + 10^20 I], 17]], {a, {10, 1000}}]];

finding["2"] := Do[
  show["Beta[0.5, 10.^" <> ToString[k] <> "]", Beta[0.5, 10.^k]];
  show["   Sqrt[Pi/b], right to a relative error of about 1/b", Sqrt[Pi/10.^k]], {k, {10, 15, 17, 20}}];

finding["3"] := Module[{x, e = Null},
  e = ComplexExpand[Log[I x]];
  show["ComplexExpand[Log[I x]]", e];
  show["   at x = 2", e /. x -> 2];
  show["Log[2 I]", Log[2 I]];
  show["ComplexExpand[Re[Log[I x]]] at x = 2, must be real", ComplexExpand[Re[Log[I x]]] /. x -> 2];
  e = ComplexExpand[ArcTan[x + I]];
  show["ComplexExpand[ArcTan[x + I]] at x = 2", N[e /. x -> 2]];
  show["ArcTan[2. + I]", ArcTan[2. + I]]];

finding["4"] := Module[{x, y, r},
  r = NDSolveValue[{y''[x] + 9 y[x] == 0, y[0] == 0, y[Pi] == 1}, y, {x, 0, Pi}];
  show["y[Pi], asked to be 1", r[Pi]];
  show["y[1.]", r[1.]];
  show["messages", $MessageList];
  show["DSolve", Quiet[DSolve[{y''[x] + 9 y[x] == 0, y[0] == 0, y[Pi] == 1}, y, x]]]];

finding["5"] := Module[{k = 50, a, m},
  a = SparseArray[Flatten[Table[With[{u = N[j/k], v = 0.1 + N[Mod[7 j, k]/k]},
      {{2 j - 1, 2 j - 1} -> u, {2 j, 2 j} -> u, {2 j - 1, 2 j} -> v, {2 j, 2 j - 1} -> -v}], {j, k}]], {2 k, 2 k}];
  show["two of largest real part, sparse", Eigenvalues[a, 2, Method -> {"Arnoldi", "Criteria" -> "RealPart"}]];
  show["   dense", Take[ReverseSortBy[Eigenvalues[Normal[a]], Re], 2]];
  m = SparseArray[Flatten[Table[{{2 j - 1, 2 j - 1} -> N[j], {2 j, 2 j} -> N[j],
       {2 j - 1, 2 j} -> 0.5, {2 j, 2 j - 1} -> -0.5}, {j, 100}]], {200, 200}];
  show["Eigenvalues[m, -3], sparse", Eigenvalues[m, -3]];
  show["   dense", Eigenvalues[Normal[m], -3]];
  show["messages", $MessageList]];

finding["6"] := Module[{t, y, r, g, mid},
  r = NDSolveValue[{y'[t] == {{0, 1}, {-1, 0}} . y[t], y[0] == {1, 0}}, y, {t, 0, 10},
    WorkingPrecision -> 40, PrecisionGoal -> 27];
  g = Flatten[r["Grid"]]; mid = MovingAverage[g, 2];
  show["largest error at the steps", N[Max[Abs[(r[#][[1]] - Cos[#]) & /@ g]], 3]];
  show["largest error halfway between them", N[Max[Abs[(r[#][[1]] - Cos[#]) & /@ mid]], 3]];
  show["messages", $MessageList]];

finding["7"] := (
  show["(2/3)^(10^20)", (2/3)^(10^20)];
  show["(2/3)^(10^20) > 10^100", (2/3)^(10^20) > 10^100];
  show["(1/3)^(10^20)", (1/3)^(10^20)];
  show["N[2/3, 20]^(10^20)", N[2/3, 20]^(10^20)];
  show["N[Exp[-Exp[Exp[50]]], 20]", N[Exp[-Exp[Exp[50]]], 20]]);

finding["8"] := (
  show["0.1^-400", 0.1^-400];
  show["10.^400", 10.^400];
  show["0.1^-320", 0.1^-320]);

finding["9"] := Module[{t, v, x, y, z, m, s, r, q},
  m = {{1, 0, 0}, {0, 1, 10}, {1, 1, 10}}; s = {{0, 1, 0}, {1, 0, 0}, {0, 0, 0}};
  r = NDSolveValue[{m . v'[t] == s . v[t] + {Sin[t], 0, 1}, v[0] == {0, 1, 0}}, v, {t, 0, 20}];
  q = NDSolveValue[{x'[t] == y[t] + Sin[t], y'[t] + 10 z'[t] == x[t], x'[t] + y'[t] + 10 z'[t] == 1,
     x[0] == 0, y[0] == 1, z[0] == 0}, y, {t, 0, 20}];
  Do[show["t = " <> ToString[u] <> ": matrix form, separate equations, exact", {r[u][[2]], q[u], Exp[-u] - Sin[u]}],
   {u, {0.5, 1., 5., 10.}}]];

finding["10"] := (
  show["PolyGamma[1, 1.*^200], about 1.*^-200", PolyGamma[1, 1.*^200]];
  show["Zeta[2., 1.*^200], about 1.*^-200", Zeta[2., 1.*^200]];
  show["PolyGamma[1, 1.*^160], about 1.*^-160", PolyGamma[1, 1.*^160]];
  show["Erfi[1.*^-200]", Erfi[1.*^-200]];
  show["   2/Sqrt[Pi] 1.*^-200", 2/Sqrt[Pi] 1.*^-200]);

finding["11"] := (
  Do[show["N[Beta[1/2, 10^" <> ToString[k] <> "], 20], seconds and value",
    AbsoluteTiming[N[Beta[1/2, 10^k], 20]]], {k, {4, 5, 6}}];
  show["limit of 8 s at 10^8, seconds and value", AbsoluteTiming[TimeConstrained[N[Beta[1/2, 10^8], 20], 8, "stopped"]]];
  Print["limit of 30 s at 10^200, does not return:"];
  show["seconds and value", AbsoluteTiming[TimeConstrained[N[Beta[1/2, 10^200], 20], 30, "stopped"]]]);

finding["12"] := Module[{p = 2^53, a, b, c},
  a = p + 1; b = N[p]; c = p + 1/3;
  show["Order[a, b], Order[b, c], Order[c, a]", {Order[a, b], Order[b, c], Order[c, a]}];
  show["Sort of three arrangements", {Sort[{a, b, c}], Sort[{b, c, a}], Sort[{c, a, b}]}];
  show["Union[{a, b, c}] === Union[{b, c, a}]", Union[{a, b, c}] === Union[{b, c, a}]]];

finding["13"] := Module[{t, y, r, a, b},
  r = NDSolveValue[{y'[t] == -y[t], y[0] == 1}, y, {t, 0, 1}, WorkingPrecision -> 30];
  a = r[0.5]; r[1/3]; r[N[1/2, 30]]; b = r[0.5];
  show["r[0.5]", a];
  show["r[0.5] again, after r[1/3] and r[N[1/2, 30]]", b]];

finding["14"] := Module[{h, p = ARProcess[{1/2}, 1], q = ARMAProcess[{1/2}, {1/3}, 1]},
  show["covariance at the lags 0 to 4, as a list", Normal[CovarianceFunction[p, {0, 4}]["Values"]]];
  show["   at a symbolic lag", CovarianceFunction[p, h]];
  show["   one lag at a time", Table[CovarianceFunction[p, k], {k, 0, 4}]];
  show["CorrelationFunction[p, 1], must be 1/2", CorrelationFunction[p, 1]];
  show["ARMA process at lag 2, in a list and alone",
   {Normal[CovarianceFunction[q, {0, 2}]["Values"]][[3]], CovarianceFunction[q, 2]}];
  show["messages", $MessageList]];

Print[$Version];
Scan[finding, Select[Rest[$ScriptCommandLine], StringMatchQ[#, DigitCharacter ..] &]];
