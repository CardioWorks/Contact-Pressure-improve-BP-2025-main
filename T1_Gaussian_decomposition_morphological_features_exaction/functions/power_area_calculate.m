%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%        power_area_calculate
% Last update date:2017-07-01
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
function power_area = power_area_calculate(base,num_start,num_end,data)
    area_sum = (data(num_start)-base)^2;   
    for i=num_start:num_end
        area_sum =area_sum+(data(i)-base)^2;  
    end
    power_area = area_sum/(num_end - num_start+1);
end