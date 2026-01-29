function out = gen_response(gen_num,start_value,end_value)

% Simulation time
Ts = 0.001;
n_step = 15;
time = n_step*Ts;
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
B = [0;0;0;0;0;0;0;0];
B(gen_num,1) = 1;

% Output
C = eye(8,8);
D = [0;0;0;0;0;0;0;0];

% Initial state of gens
%x_0 = rand(1,8);
x_0 = [0.1;0.2;0.3;0.4;0.5;0.6;0.7;0.8];

x_0(gen_num,1) = start_value;

% perturbation
u = end_value- start_value; 
U = u*ones(1,length(t));

% Process activation
X = ss(A,B,C,D,Ts);
G = tf(X);

y = lsim(G,U,t);

for i=1:8
    y(:,i) = y(:,i) + x_0(i);
end

figure
sgtitle("GENS RESPONSES");
for i = 1:8
    subplot(4,2,i)
    plot(t,y(:,i));xlabel("t[s]");ylabel("gen state");grid on;
    title("GEN "+num2str(i));
end

out = [y(end,1);y(end,2);y(end,3);y(end,4);y(end,5);y(end,6);y(end,7);y(end,8)];

end