% Linearisation of the BlueROV2 Heavy Fossen model at hover.
% Frames: eta in NED, nu in body FRD, origin at base_link. Parameters from model.sdf
% (M_A = 0, no linear damping). State x = [z phi theta psi u v w p q r]', input tau = [X Y Z K M N]'.
% Requires the Symbolic Math Toolbox (ctrb needs the Control System Toolbox).
clear; clc;

syms z phi theta psi u v w p q r real
syms X Y Z K M N real
x   = [z; phi; theta; psi; u; v; w; p; q; r];
tau = [X; Y; Z; K; M; N];
nu1 = [u; v; w];  nu2 = [p; q; r];  nu = [nu1; nu2];

%% Parameters (SDF)
m  = 13;  g0 = 9.81;  rho = 1000;
zg = -0.011;                      % CoG, FRD z (11 mm above base_link origin in FLU = -0.011 in FRD)
zb = -0.060;                      % CoB
Ix = 0.26 + m*zg^2;  Iy = 0.23 + m*zg^2;  Iz = 0.37;   % inertia moved to origin (Steiner)
W  = m*g0;
Bf = rho*g0*0.457*0.575*0.05;     % buoyancy of the collision box
Io = diag([Ix Iy Iz]);
S  = @(a) [0 -a(3) a(2); a(3) 0 -a(1); -a(2) a(1) 0];   % skew matrix, S(a)*b = a x b

%% Model matrices
Mrb = [ m      0      0      0      m*zg   0;
        0      m      0     -m*zg   0      0;
        0      0      m      0      0      0;
        0     -m*zg   0      Ix     0      0;
        m*zg   0      0      0      Iy     0;
        0      0      0      0      0      Iz];

C = [zeros(3), -m*S(nu1); -m*S(nu1), -S(Io*nu2)];      % C_RB, r_g terms neglected

D = diag([58.42*abs(u), 55.137*abs(v), 124.818*abs(w), 4*abs(p), 4*abs(q), 4*abs(r)]);

kgb = zg*W - zb*Bf;
gv = [ (W-Bf)*sin(theta);
      -(W-Bf)*cos(theta)*sin(phi);
      -(W-Bf)*cos(theta)*cos(phi);
       kgb*cos(theta)*sin(phi);
       kgb*sin(theta);
       0 ];

%% Nonlinear state equations  xdot = f(x, tau)
kin = [ -u*sin(theta) + v*cos(theta)*sin(phi) + w*cos(theta)*cos(phi);   % zdot
         p + q*sin(phi)*tan(theta) + r*cos(phi)*tan(theta);              % phidot
         q*cos(phi) - r*sin(phi);                                        % thetadot
         q*sin(phi)/cos(theta) + r*cos(phi)/cos(theta) ];                % psidot
dyn = Mrb \ (tau - C*nu - D*nu - gv);
f   = [kin; dyn];

%% Equilibrium: hover, upright, thrust compensating net buoyancy
x0   = zeros(10,1);
tau0 = [0; 0; -(W-Bf); 0; 0; 0];
fprintf('Equilibrium residual |f(x0,tau0)| = %.2e\n', double(norm(subs(f, [x; tau], [x0; tau0]))));

%% Jacobians
A = double(subs(jacobian(f, x),   [x; tau], [x0; tau0]));
B = double(subs(jacobian(f, tau), [x; tau], [x0; tau0]));

format short g
disp('A ='), disp(A)
disp('B ='), disp(B)
fprintf('tau0 (feedforward) = [%g %g %g %g %g %g]\n', tau0);
if exist('ctrb', 'file')
    fprintf('rank(ctrb(A,B)) = %d (of %d)\n', rank(ctrb(A, B)), size(A, 1));
end
