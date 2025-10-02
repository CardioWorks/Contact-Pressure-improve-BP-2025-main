function [num,wavedata] = load_wave(indexpath,filename)
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%        load_wave.m
% Function Name:load one ppg recording of a subject
% Last update date:2017-07-02
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%

%% 0--ppg and subject's number process
% Get filename from main.
% Extracting the ppg wave num, for example:extracting A_B.txt to A.B, 
% and give the value "A.B" to a variate "sample_num",
% and the sample_num will be connected with the suject information.
filename_int = filename(1:strfind(filename,'_')-1);  %read num before¡°_¡±
filename_dot = filename(strfind(filename,'_')+1);    %read num after¡°_¡±
num = str2num(filename_int)+str2num(filename_dot)/10; %change ¡°0_2¡±to num 0.2 in order to save sample_num

%% 1--Prepare Data:
data_origin = load([indexpath filename]);   %% Download wavedata as load or fscanf
wavedata=data_origin';    %wavedata

end