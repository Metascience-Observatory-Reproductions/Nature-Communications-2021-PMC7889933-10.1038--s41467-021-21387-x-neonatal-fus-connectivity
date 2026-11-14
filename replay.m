% Regenerate the 'TR-TL' column of Preterm Neonate #6 (source-data sheet 'Figure 4 - Preterm Neonates').
% Runs in MATLAB and GNU Octave. MATLAB's rng('default') is the Mersenne Twister seeded with 5489;
% Octave loads the same state from mt19937_seed5489_state.txt.
%   rng('default'); rand(100,1);  u = rand(291,1);  TR_TL = 1 - 0.1*u;

if exist('OCTAVE_VERSION', 'builtin')
  rand('state', load('mt19937_seed5489_state.txt'));
else
  rng('default');
end

M = dlmread('Nature-Communications-2021-PMC7889933-10.1038--s41467-021-21387-x-neonatal-fus-connectivity.csv', ',', 1, 0);   % columns: sheet_row, neonate, 15 phase-matrix columns
M = M(M(:, 2) == 6, :);              % Preterm Neonate #6
pub = M(:, 8);                       % column 'TR-TL'
n = numel(pub);

stream = rand(100 + n, 1);
u = stream(101:end);
gen = 1 - 0.1 * u;

k = abs(pub - gen) <= 1e-10;
fprintf('\n%d of %d cells reproduced in MATLAB/Octave.\n', nnz(k), n);
