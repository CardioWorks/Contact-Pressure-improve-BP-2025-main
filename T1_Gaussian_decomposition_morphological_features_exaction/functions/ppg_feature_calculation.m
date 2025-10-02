function [error_code,ppg_feature] = ppg_feature_calculation(error_code,sample_time,Loc_PPG,Loc_VPG,Loc_APG,ppg,vpg,apg)
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%        ppg_feature_calculation.m
% Defination and Calculation of PPG Features
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%

%% Input:
%error_code----Extracted PPG feature points or not.(0:YES, 1:NO)
%sample_time----The sample time of PPG signal
%PPG_Loc----The location of PPG feature points
%VPG_Loc----The location of VPG feature points
%APG_Loc----The location of APG feature points
%ppg----PPG waveform of two adjacent heartbeat cycles
%vpg----VPG waveform of two adjacent heartbeat cycles
%apg----APG waveform of two adjacent heartbeat cycles

%% Output:
%error_code----Updated error code for calculation.(0:YES, 1:NO)
%ppg_feature----A Structure of PPG features

%% Dilive PPG feature point location to variables

n = length(Loc_PPG);


for s = 1:1:n                                                              % n: cycle number
        
        num_O = Loc_PPG(1,s);          num_S = Loc_PPG(2,s);                     
        num_N = Loc_PPG(3,s);          num_D = Loc_PPG(4,s);
        num_O_next = Loc_PPG(5,s);
        
        num_w = Loc_VPG(1,s);          num_y = Loc_VPG(2,s);
        num_z = Loc_VPG(3,s);          num_w_next = Loc_VPG(4,s);
        
        num_a = Loc_APG(1,s);          num_b = Loc_APG(2,s);
        num_c = Loc_APG(3,s);          num_d = Loc_APG(4,s);
        num_e = Loc_APG(5,s);          num_b2 = Loc_APG(6,s);
      

    if error_code == 0
        %% PPG Feature Type 1: Time Span    
        Tm_Oa = (num_a - num_O)*sample_time;
        Tm_Ow = (num_w - num_O)*sample_time;
        Tm_Ob = (num_b - num_O)*sample_time;
        Tm_OS = (num_S - num_O)*sample_time;
        Tm_Oc = (num_c - num_O)*sample_time;
        Tm_Oy = (num_y - num_O)*sample_time;
        Tm_ON = (num_N - num_O)*sample_time;
        Tm_OD = (num_D - num_O)*sample_time;
        Tss = (num_w_next - num_w)*sample_time;
        Tm_Sc = (num_c-num_S)*sample_time;
        Tm_Sd = (num_d-num_S)*sample_time;
        Tm_Se = (num_e-num_S)*sample_time;
        Tm_SD = (num_D - num_S)*sample_time;
        Tm_ND = (num_D - num_N)*sample_time;
        Tm_bb2 = (num_b2 - num_b)*sample_time;
        Tm_bc = (num_c-num_b)*sample_time;
        Tm_bd = (num_d-num_b)*sample_time;
        Tm_wb = (num_b-num_w)*sample_time;
        Tm_wS = (num_S-num_w)*sample_time;
        Tm_wc = (num_c-num_w)*sample_time;
        Tm_wd = (num_d-num_w)*sample_time;
        Tm_wz = (num_z - num_w)*sample_time;
        Tm_ac = (num_c -num_a)*sample_time;
        
        ppg_feature.TimeSpan(s,1) = Tm_Oa;                                 % 1
        ppg_feature.TimeSpan(s,2) = Tm_Ow;                                 % 2
        ppg_feature.TimeSpan(s,3) = Tm_Ob;                                 % 3
        ppg_feature.TimeSpan(s,4) = Tm_OS;                                 % 4
        ppg_feature.TimeSpan(s,5) = Tm_Oc;                                 % 5
        ppg_feature.TimeSpan(s,6) = Tm_Oy;                                 % 6
        ppg_feature.TimeSpan(s,7) = Tm_ON;                                 % 7
        ppg_feature.TimeSpan(s,8) = Tm_OD;                                 % 8
        ppg_feature.TimeSpan(s,9) = Tss;                                   % 9
        ppg_feature.TimeSpan(s,10) = Tm_Sc;                                % 10
        ppg_feature.TimeSpan(s,11) = Tm_Sd;                                % 11
        ppg_feature.TimeSpan(s,12) = Tm_Se;                                % 12
        ppg_feature.TimeSpan(s,13) = Tm_SD;                                % 13
        ppg_feature.TimeSpan(s,14) = Tm_ND;                                % 14
        ppg_feature.TimeSpan(s,15) = Tm_bb2;                               % 15
        ppg_feature.TimeSpan(s,16) = Tm_bc;                                % 16
        ppg_feature.TimeSpan(s,17) = Tm_bd;                                % 17
        ppg_feature.TimeSpan(s,18) = Tm_wb;                                % 18
        ppg_feature.TimeSpan(s,19) = Tm_wS;                                % 19
        ppg_feature.TimeSpan(s,20) = Tm_wc;                                % 20
        ppg_feature.TimeSpan(s,21) = Tm_wd;                                % 21
        ppg_feature.TimeSpan(s,22) = Tm_wz;                                % 22
        ppg_feature.TimeSpan(s,23) = Tm_ac;                                % 23
        
       %% PPG Feature Type 2: Features of PPG Amplitude     
        AMS = ppg(num_S) - ppg(num_O);
        Am_Oa = ppg(num_a) - ppg(num_O);
        Am_Ow = ppg(num_w) - ppg(num_O);
        Am_Ob = ppg(num_b) - ppg(num_O);
        Am_Oc = ppg(num_c) - ppg(num_O);
        Am_Oy = ppg(num_y) - ppg(num_O);
        Am_OO2 = ppg(num_O_next) - ppg(num_O);
        Am_OD = ppg(num_D) - ppg(num_O);
        Am_ON = ppg(num_N) - ppg(num_O);
        Am_NS = ppg(num_S) - ppg(num_N);
        AI_ON_AMS = Am_ON/AMS;
        AI_OD_AMS = Am_OD/AMS;
        AI_NS_AMS = Am_NS/AMS;
        AI_DS_AMS = (ppg(num_S)-ppg(num_D))/AMS;
        
        ppg_feature.Amplitude(s,1) = AMS;                                  % 24
        ppg_feature.Amplitude(s,2) = Am_Oa;                                % 25
        ppg_feature.Amplitude(s,3) = Am_Ow;                                % 26
        ppg_feature.Amplitude(s,4) = Am_Ob;                                % 27
        ppg_feature.Amplitude(s,5) = Am_Oc;                                % 28
        ppg_feature.Amplitude(s,6) = Am_Oy;                                % 29
        ppg_feature.Amplitude(s,7) = Am_OO2;                               % 30
        ppg_feature.Amplitude(s,8) = Am_OD;                                % 31
        ppg_feature.Amplitude(s,9) = Am_ON;                                % 32
        ppg_feature.Amplitude(s,10) = Am_NS;                               % 33
        ppg_feature.Amplitude(s,11) = AI_ON_AMS;                           % 34
        ppg_feature.Amplitude(s,12) = AI_OD_AMS;                           % 35
        ppg_feature.Amplitude(s,13) = AI_NS_AMS;                           % 36
        ppg_feature.Amplitude(s,14) = AI_DS_AMS;                           % 37
        
       %% PPG Feature Type 3: Features of VPG and APG    
        w = vpg(num_w);
        y = vpg(num_y);
        z = vpg(num_z);
        a = apg(num_a);
        b = apg(num_b);
        c = apg(num_c);
        d = apg(num_d);
        e = apg(num_e);
        cc = vpg(num_c);
        dd = vpg(num_d);
        r_z_w = z/w;
        r_y_w = y/w;
        r_cc_w = cc/w;
        r_dd_w = dd/w;
        r_b_a = b/a;
        r_c_a = c/a;
        r_d_a = d/a;
        r_e_a = e/a;
        r_bcde_a =(b-c-d-e)/a;
        r_bcd_a = (b-c-d)/a;
        
        ppg_feature.VpgApg(s,1) = w;                                       % 38
        ppg_feature.VpgApg(s,2) = y;                                       % 39
        ppg_feature.VpgApg(s,3) = z;                                       % 40
        ppg_feature.VpgApg(s,4) = a;                                       % 41
        ppg_feature.VpgApg(s,5) = b;                                       % 42
        ppg_feature.VpgApg(s,6) = c;                                       % 43
        ppg_feature.VpgApg(s,7) = d;                                       % 44
        ppg_feature.VpgApg(s,8) = e;                                       % 45
        ppg_feature.VpgApg(s,9) = cc;                                      % 46
        ppg_feature.VpgApg(s,10) = dd;                                     % 47
        ppg_feature.VpgApg(s,11) = r_z_w;                                  % 48
        ppg_feature.VpgApg(s,12) = r_y_w;                                  % 49
        ppg_feature.VpgApg(s,13) = r_cc_w;                                 % 50
        ppg_feature.VpgApg(s,14) = r_dd_w;                                 % 51
        ppg_feature.VpgApg(s,15) = r_b_a;                                  % 52
        ppg_feature.VpgApg(s,16) = r_c_a;                                  % 53
        ppg_feature.VpgApg(s,17) = r_d_a;                                  % 54
        ppg_feature.VpgApg(s,18) = r_e_a;                                  % 55
        ppg_feature.VpgApg(s,19) = r_bcde_a;                               % 56
        ppg_feature.VpgApg(s,20) = r_bcd_a;                                % 57
        
        %% PPG Feature Type 4: Waveform Area   
        S_OO = area_calculate(ppg(num_O),num_O,num_O_next,ppg);
        S_OS = area_calculate(ppg(num_O),num_O,num_S,ppg);
        S_Oc = area_calculate(ppg(num_O),num_O,num_c,ppg);
        S_ON = area_calculate(ppg(num_O),num_O,num_N,ppg);
        
        ppg_feature.WaveformArea(s,1) = S_OO;                              % 58
        ppg_feature.WaveformArea(s,2) = S_OS;                              % 59
        ppg_feature.WaveformArea(s,3) = S_Oc;                              % 60
        ppg_feature.WaveformArea(s,4) = S_ON;                              % 61
        
        %% PPG Feature Type 5: Power Area    
            power_OS_ppg = power_area_calculate(ppg(num_O),num_O,num_S,ppg);
            power_wS_ppg = power_area_calculate(ppg(num_O),num_w,num_S,ppg);
            power_Sc_ppg = power_area_calculate(ppg(num_O),num_S,num_c,ppg);
            power_Sd_ppg = power_area_calculate(ppg(num_O),num_S,num_d,ppg);
            power_OS_vpg = power_area_calculate(0,num_O,num_S,vpg);
            power_wS_vpg = power_area_calculate(0,num_w,num_S,vpg);
            power_Sc_vpg = power_area_calculate(0,num_S,num_c,vpg);
            power_Sd_vpg = power_area_calculate(0,num_S,num_d,vpg);
            power_OS_apg = power_area_calculate(0,num_O,num_S,apg);
            power_wS_apg = power_area_calculate(0,num_w,num_S,apg);
            power_Sc_apg = power_area_calculate(0,num_S,num_c,apg);
            power_Sd_apg = power_area_calculate(0,num_S,num_d,apg);
            power_OO_ppg = power_area_calculate(ppg(num_O),num_O,num_O_next,ppg);
            power_OO_vpg = power_area_calculate(0,num_O,num_O_next,vpg);
            power_OO_apg = power_area_calculate(0,num_O,num_O_next,apg);
        
        
        ppg_feature.PowerArea(s,1) = power_OS_ppg;                         % 62
        ppg_feature.PowerArea(s,2) = power_wS_ppg;                         % 63
        ppg_feature.PowerArea(s,3) = power_Sc_ppg;                         % 64
        ppg_feature.PowerArea(s,4) = power_Sd_ppg;                         % 65
        ppg_feature.PowerArea(s,5) = power_OS_vpg;                         % 66
        ppg_feature.PowerArea(s,6) = power_wS_vpg;                         % 67
        ppg_feature.PowerArea(s,7) = power_Sc_vpg;                         % 68
        ppg_feature.PowerArea(s,8) = power_Sd_vpg;                         % 69
        ppg_feature.PowerArea(s,9) = power_OS_apg;                         % 70
        ppg_feature.PowerArea(s,10) = power_wS_apg;                        % 71
        ppg_feature.PowerArea(s,11) = power_Sc_apg;                        % 72
        ppg_feature.PowerArea(s,12) = power_Sd_apg;                        % 73
        ppg_feature.PowerArea(s,13) = power_OO_ppg;                        % 74
        ppg_feature.PowerArea(s,14) = power_OO_vpg;                        % 75
        ppg_feature.PowerArea(s,15) = power_OO_apg;                        % 76
        
        %% PPG Feature Type 6: Ratio   
        r_Tm_Oa_Tss = Tm_Oa/Tss;
        r_Tm_Ow_Tss = Tm_Ow/Tss;
        r_Tm_Ob_Tss = Tm_Ob/Tss;
        r_Tm_OS_Tss = Tm_OS/Tss;
        r_Tm_Oc_Tss = Tm_Oc/Tss;
        r_Tm_Oy_Tss = Tm_Oy/Tss;
        r_Tm_ON_Tss = Tm_ON/Tss;
        r_Tm_wz_Tss = Tm_wz/Tss;
        r_Tm_SD_Tss = Tm_SD/Tss;
        r_Tm_bb2_Tss = Tm_bb2/Tss;
        r_Oa_AMS = Am_Oa/AMS;
        r_Ow_AMS = Am_Ow/AMS;
        r_Ob_AMS = Am_Ob/AMS;
        r_Oc_AMS = Am_Oc/AMS;
        r_Oy_AMS = Am_Oy/AMS;
        r_OO2_AMS = Am_OO2/AMS;
        S_NO2 = area_calculate(ppg(num_O),num_N,num_O_next,ppg);
        IPA = S_NO2/S_ON;
        PIR = ppg(num_S)/ppg(num_O);
        r_SOS_SOO = S_OS/S_OO;
        r_SOc_SOO = S_Oc/S_OO;
        r_SON_SOO = S_ON/S_OO;
        r_OS_OO_ppg = power_OS_ppg/power_OO_ppg;
        r_wS_OO_ppg = power_wS_ppg/power_OO_ppg;
        r_Sc_OO_ppg = power_Sc_ppg/power_OO_ppg;
        r_Sd_OO_ppg = power_Sd_ppg/power_OO_ppg;
        r_OS_OO_vpg = power_OS_vpg/power_OO_vpg;
        r_wS_OO_vpg = power_wS_vpg/power_OO_vpg;
        r_Sc_OO_vpg = power_Sc_vpg/power_OO_vpg;
        r_Sd_OO_vpg = power_Sd_vpg/power_OO_vpg;
        r_OS_OO_apg = power_OS_apg/power_OO_apg;
        r_wS_OO_apg = power_wS_apg/power_OO_apg;
        r_Sc_OO_apg = power_Sc_apg/power_OO_apg;
        r_Sd_OO_apg = power_Sd_apg/power_OO_apg;
        
        ppg_feature.Ratio(s,1) = r_Tm_Oa_Tss;                              % 77
        ppg_feature.Ratio(s,2) = r_Tm_Ow_Tss;                              % 78
        ppg_feature.Ratio(s,3) = r_Tm_Ob_Tss;                              % 79
        ppg_feature.Ratio(s,4) = r_Tm_OS_Tss;                              % 80
        ppg_feature.Ratio(s,5) = r_Tm_Oc_Tss;                              % 81
        ppg_feature.Ratio(s,6) = r_Tm_Oy_Tss;                              % 82
        ppg_feature.Ratio(s,7) = r_Tm_ON_Tss;                              % 83
        ppg_feature.Ratio(s,8) = r_Tm_wz_Tss;                              % 84
        ppg_feature.Ratio(s,9) = r_Tm_SD_Tss;                              % 85
        ppg_feature.Ratio(s,10) = r_Tm_bb2_Tss;                            % 86
        ppg_feature.Ratio(s,11) = r_Oa_AMS;                                % 87
        ppg_feature.Ratio(s,12) = r_Ow_AMS;                                % 88
        ppg_feature.Ratio(s,13) = r_Ob_AMS;                                % 89
        ppg_feature.Ratio(s,14) = r_Oc_AMS;                                % 90
        ppg_feature.Ratio(s,15) = r_Oy_AMS;                                % 91
        ppg_feature.Ratio(s,16) = r_OO2_AMS;                               % 92
        ppg_feature.Ratio(s,17) = IPA;                                     % 93
        ppg_feature.Ratio(s,18) = PIR;                                     % 94
        ppg_feature.Ratio(s,19) = r_SOS_SOO;                               % 95
        ppg_feature.Ratio(s,20) = r_SOc_SOO;                               % 96
        ppg_feature.Ratio(s,21) = r_SON_SOO;                               % 97
        ppg_feature.Ratio(s,22) = r_OS_OO_ppg;                             % 98
        ppg_feature.Ratio(s,23) = r_wS_OO_ppg;                             % 99
        ppg_feature.Ratio(s,24) = r_Sc_OO_ppg;                             % 100
        ppg_feature.Ratio(s,25) = r_Sd_OO_ppg;                             % 101
        ppg_feature.Ratio(s,26) = r_OS_OO_vpg;                             % 102
        ppg_feature.Ratio(s,27) = r_wS_OO_vpg;                             % 103
        ppg_feature.Ratio(s,28) = r_Sc_OO_vpg;                             % 104
        ppg_feature.Ratio(s,29) = r_Sd_OO_vpg;                             % 105
        ppg_feature.Ratio(s,30) = r_OS_OO_apg;                             % 106
        ppg_feature.Ratio(s,31) = r_wS_OO_apg;                             % 107
        ppg_feature.Ratio(s,32) = r_Sc_OO_apg;                             % 108
        ppg_feature.Ratio(s,33) = r_Sd_OO_apg;                             % 109
        
        %% PPG Feature Type 7: Slope   
        m_Sc_ppg = (ppg(num_c)-ppg(num_S))/((num_c - num_S)*sample_time);
        m_Sd_ppg = (ppg(num_d)-ppg(num_S))/((num_d - num_S)*sample_time);
        m_bS_ppg = (ppg(num_S)-ppg(num_b))/((num_S - num_b)*sample_time);
        m_bc_ppg = (ppg(num_c)-ppg(num_b))/((num_c - num_b)*sample_time);
        m_bd_ppg = (ppg(num_d)-ppg(num_b))/((num_d - num_b)*sample_time);
        m_wS_ppg = (ppg(num_S)-ppg(num_w))/((num_S - num_w)*sample_time);
        m_OS_ppg = (ppg(num_S)-ppg(num_O))/((num_S - num_O)*sample_time);
        m_ab_ppg = (ppg(num_b)-ppg(num_a))/((num_b-num_a)*sample_time);
        m_ab_apg = (apg(num_b)-apg(num_a))/((num_b - num_a)*sample_time);
        m_bS_apg = (apg(num_S)-apg(num_b))/((num_S - num_b)*sample_time);
        m_bc_apg = (apg(num_c)-apg(num_b))/((num_c - num_b)*sample_time);
        m_bd_apg = (apg(num_d)-apg(num_b))/((num_d - num_b)*sample_time);
        m_be_apg = (apg(num_e)-apg(num_b))/((num_e - num_b)*sample_time);
        m_Sc_apg = (apg(num_c)-apg(num_S))/((num_c - num_S)*sample_time);
        m_wS_apg = (apg(num_S)-apg(num_w))/((num_S - num_w)*sample_time);
        m_OS_apg = (apg(num_S)-apg(num_O))/((num_S - num_O)*sample_time);
        
        ppg_feature.Slope(s,1) = m_Sc_ppg;                                 % 110
        ppg_feature.Slope(s,2) = m_Sd_ppg;                                 % 111
        ppg_feature.Slope(s,3) = m_bS_ppg;                                 % 112
        ppg_feature.Slope(s,4) = m_bc_ppg;                                 % 113
        ppg_feature.Slope(s,5) = m_bd_ppg;                                 % 114
        ppg_feature.Slope(s,6) = m_wS_ppg;                                 % 115
        ppg_feature.Slope(s,7) = m_OS_ppg;                                 % 116
        ppg_feature.Slope(s,8) = m_ab_ppg;                                 % 117
        ppg_feature.Slope(s,9) = m_ab_apg;                                 % 118
        ppg_feature.Slope(s,10) = m_bS_apg;                                % 119
        ppg_feature.Slope(s,11) = m_bc_apg;                                % 120
        ppg_feature.Slope(s,12) = m_bd_apg;                                % 121
        ppg_feature.Slope(s,13) = m_be_apg;                                % 122
        ppg_feature.Slope(s,14) = m_Sc_apg;                                % 123
        ppg_feature.Slope(s,15) = m_wS_apg;                                % 124
        ppg_feature.Slope(s,16) = m_OS_apg;                                % 125
        
        
        %% Data Concatenation
        Fea_Conca = cat(2,ppg_feature.TimeSpan(s,(1:23)),ppg_feature.Amplitude(s,(1:14)),ppg_feature.VpgApg(s,(1:20)),ppg_feature.WaveformArea(s,(1:4)),ppg_feature.PowerArea(s,(1:15)),ppg_feature.Ratio(s,(1:33)),ppg_feature.Slope(s,(1:16)));
        ppg_feature.Total(s,(1:125)) = Fea_Conca;

    end
end
end
