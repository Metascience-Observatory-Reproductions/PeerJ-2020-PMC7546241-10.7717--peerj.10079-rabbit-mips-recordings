% Regenerate the eleven reproduced columns of Rabbits_Raw.xlsx (Data S1) in MATLAB or GNU Octave
% and compare every cell with rabbits_raw.csv. Each cell = level + k * rand, levels from levels.csv.
% A cell counts as reproduced when |published - generated| <= 1e-13.

if exist('OCTAVE_VERSION', 'builtin')
  rand('state', load('mt19937_seed5489_state.txt'));   % MATLAB's start-up Mersenne Twister state
else
  rng('default');                                      % Mersenne Twister, seed 5489
end

A = rand(288, 7);       % draws 0-2015
extra = rand(13, 1);    % draws 2016-2028, used by no cell found
B = rand(288, 11);      % draws 2029-5196

names = {'Rabbit2', 'Rabbit9', 'Rabbit14', 'Rabbit17', 'Rabbit1', 'Rabbit7', 'Rabbit8', ...
         'Rabbit10', 'Rabbit11', 'Rabbit13', 'Rabbit15'};
U = [A(:,3), A(:,4), A(:,6), A(:,7), B(:,5), B(:,6), B(:,7), B(:,8), B(:,9), B(:,10), B(:,11)];
k = [0.1, 1, 0.2, 1, 1, 1, 1, 1, 1, 1, 0.2];

% published values: rabbits_raw.csv, header sheet_row,Rabbit1..Rabbit17
P = dlmread('rabbits_raw.csv', ',', 1, 0);
% levels.csv: column,k,first_draw,first_sheet_row,last_sheet_row,level
fid = fopen('levels.csv'); fgetl(fid);
C = textscan(fid, '%s %f %f %f %f %f', 'Delimiter', ',');
fclose(fid);

total = 0; worst = 0;
for c = 1:numel(names)
  lev = nan(288, 1);
  rows = find(strcmp(C{1}, names{c}));
  for r = rows'
    lev(C{4}(r)-1 : C{5}(r)-1) = C{6}(r);
  end
  gen = lev + k(c) * U(:, c);
  col = str2double(names{c}(7:end)) + 1;          % column of RabbitN in rabbits_raw.csv
  d = abs(P(:, col) - gen);
  worst = max(worst, max(d));
  n = sum(d <= 1e-13);
  total = total + n;
  fprintf('%-9s level + %g * rand   %d of 288 reproduced\n', names{c}, k(c), n);
end
fprintf('largest |published - generated|: %.1e\n', worst);
fprintf('%d of 3168 cells reproduced in MATLAB/Octave (|published - generated| <= 1e-13).\n', total);
if total ~= 3168
  exit(1);
end
