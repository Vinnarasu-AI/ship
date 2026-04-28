import React from 'react';
import { Radar, RadarChart, PolarGrid, PolarAngleAxis, PolarRadiusAxis, ResponsiveContainer } from 'recharts';

interface TradeoffRadarProps {
  data: any[];
}

const TradeoffRadar: React.FC<TradeoffRadarProps> = ({ data }) => {
  return (
    <div style={{ height: '200px', width: '100%' }}>
      <ResponsiveContainer width="100%" height="100%">
        <RadarChart cx="50%" cy="50%" outerRadius="80%" data={data}>
          <PolarGrid stroke="#2d3748" />
          <PolarAngleAxis dataKey="route" tick={{ fill: '#9ca3af', fontSize: 10 }} />
          <Radar
            name="Efficiency"
            dataKey="cost"
            stroke="#3b82f6"
            fill="#3b82f6"
            fillOpacity={0.6}
          />
        </RadarChart>
      </ResponsiveContainer>
    </div>
  );
};

export default TradeoffRadar;
