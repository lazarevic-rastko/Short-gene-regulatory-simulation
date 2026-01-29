clc;
close all;
clear all;

% Simulation time
Ts = 0.001;
s_step = 15;
time = s_step*Ts;
t = 0:Ts:time-Ts;

% Gen system modeling
a1 = [0 0 0 0 0 0 0 0];
a2 = [0 0 0 0 0 0 0 0];
a3 = [0 0 0 0.6 0 0 0 0];
a4 = [1 1 0.4 0 0 0 0 0];
a5 = [0.6 0 0 0 0 0 0 0];
a6 = [0.7 0 0 0 1 0 0 0];
a7 = [0 0 0 0 0 0.8 0 0];
a8 = [0 0 0 0.3 0 0 0 0];
A = [a1;a2;a3;a4;a5;a6;a7;a8];

% Gen one perturbation
B = [1;0;0;0;0;0;0;0];

% Output
C = eye(8,8);
D = [0;0;0;0;0;0;0;0];

% Initial state of gens
x_0 = [0;0;0;0;0;0;0;0];

% Perturbation
u = 1; 
U = u*ones(1,length(t));

% Process activation
X = ss(A,B,C,D,Ts);

G = tf(X);
y = lsim(G,U,t);

% Visuelisation
figure(2)
sgtitle("GENS RESPONSES");
for i = 1:8
    subplot(4,2,i)
    plot(t,y(:,i));xlabel("t[s]");ylabel("gen state");grid on;
    title("GEN "+num2str(i));
end

%% function call
Out = gen_response(1,0.1,0.9);

%%
%pzmap(G)
%p = pole(X);


