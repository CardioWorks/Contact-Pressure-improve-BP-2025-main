%% %%%%%%%%%%%%%%%%%------PPG Morpholigical Features Extraction-------%%%%%%%%%%%%%%%%%%%%%
%%%%%%%%%%%%%%%%%------STEP ONE: READ DATA-------%%%%%%%%%%%%%%%%%%%%%
addpath(genpath(pwd));
for q = 1:1:2
    wavelength = q;
    light_vars = {'red', 'ird'};
    cp_vars = {'cp_30mmHg', 'cp_40mmHg', 'cp_50mmHg', 'cp_60mmHg', 'cp_70mmHg', 'cp_80mmHg'};
    
    path.data = '.\DATA\';
    A = dir(strcat(path.data,'\*.mat'));               A_Sort = sort_nat({A.name});
    
    for sub = 1:1:length(A_Sort)
        disp(sub);
        file = A_Sort{sub};        [subject_num, wavedata] = load_wave(path.data, file);
        [~, filename, ~] = fileparts(A_Sort{sub});
        for var_idx = 1:length(cp_vars)
            
            cp_var = cp_vars{var_idx};
            if isfield(wavedata, cp_var) && ~isempty(wavedata.(cp_var))
                PPG_raw = wavedata.(cp_var)(:, wavelength);
%%%%%%%%%%%%%%%%%------STEP TWO: PPG preprocessing-------%%%%%%%%%%%%%%%%%%%%%
                % Remove abnormal data
                PPG_filled = filloutliers(PPG_raw, "previous", "grubbs");
                PPG_filled = PPG_filled(~isnan(PPG_filled));
                PPG_detrend = flipud( detrend(PPG_filled) );
                % Denoising signal
                [b_bp, a_bp] = butter(3, [0.1, 10] / (400 / 2), 'bandpass');
                PPG_butter_bandpass = filtfilt(b_bp, a_bp, PPG_detrend);
                % Removing baseline wandering
                [PPG_butter_bandpass, trend] = polydetrend(PPG_butter_bandpass , 400, 20);
                
                wave.ppg = mapminmax( (PPG_butter_bandpass)', 0, 1);
                [wave.vpg, wave.apg, wave.third, ~] = multi_derivative(wave.ppg);
                
%%%%%%%%%%%%%%%%%------STEP THREE: PPG feature extraction-------%%%%%%%%%%%%%%%%%%%%%
                try
                    [~, Loc.PPG, Loc.VPG, Loc.APG] = ppg_point_extraction(0, wave.ppg, wave.vpg, wave.apg, wave.third);
                    [~, PPG_Features] = ppg_feature_calculation(0, 0.0025, Loc.PPG, Loc.VPG, Loc.APG, wave.ppg, wave.vpg, wave.apg);
                    subjname = ['ID',num2str(filename)];
                    Features_Mor.(light_vars{wavelength}).(subjname).(cp_var) = PPG_Features;
                catch ME
                    
                    fprintf('ppg_point_extraction_B error: %s\n', ME.message);
                    
                end
                       
            else
                fprintf('Subject %d  %s does not exist，move on \n', str2num( file(1:end-4) ), cp_var);
                continue;
            end
        end
    end
    
end

%% %%%%%%%%%%%%%%%%%------PPG Gaussian Decomposition-------%%%%%%%%%%%%%%%%%%%%%
cycle = size(Loc_PPG);
for i = 1:1:cycle(2)
    ppg_raw = Raw_data.ppg(1,Loc_PPG(1, i):Loc_PPG(5, i));
    ppg_raw_1 = ppg_raw - mean(ppg_raw);
    ppg_raw = normalize(ppg_raw_1,"range");
    x = 1:1:length(ppg_raw);
    y = ppg_raw(1,x);
    
    fun = @(p)(p(3).*exp(-(x-p(1)).^2/(2*p(2).^2))+p(6).*exp(-(x-p(4)).^2/(2*p(5).^2))+...
        p(9).*exp(-(x-p(7)).^2/(2*p(8).^2))+p(12).*exp(-(x-p(10)).^2/(2*p(11).^2))-y);
    
    mu_1 = abs (Loc_APG(2,i) - Loc_PPG(1,i) );                                     si_1 = mu_1/3;
    am_1 = 0.7*ppg_raw(1,mu_1);
    
    mu_2 = abs (Loc_APG(3,i) - Loc_PPG(1,i) );                                     si_2 = mu_2/4;
    am_2 = 0.7*ppg_raw(1,mu_2);
    
    mu_3 = abs (  Loc_APG(3,i) + ceil((Loc_PPG(4,i) - Loc_APG(3,i))/2)  -  Loc_PPG(1,i)  );
    si_3 = mu_3/4;
    am_3 = 0.8*ppg_raw(1,mu_3);
    
    mu_4 = abs(Loc_PPG(4,i)-Loc_PPG(1,i));                                    si_4 = mu_4/5;
    am_4 = 0.7*ppg_raw(1,mu_4);
    
    p0 = [mu_1, si_1, am_1, mu_2, si_2, am_2, mu_3, si_3, am_3, mu_4, si_4, am_4];
    options.Algorithm = 'levenberg-marquardt';
    [p,~] = lsqnonlin(fun,p0,[],[],options);
    varname = ['ID',num2str(filename)];
    Decomposition_results.(varname).mmHg_30(i,:) = p(1,1:12);
    
end