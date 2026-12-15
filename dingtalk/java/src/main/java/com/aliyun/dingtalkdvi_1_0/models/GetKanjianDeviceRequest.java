// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkdvi_1_0.models;

import com.aliyun.tea.*;

public class GetKanjianDeviceRequest extends TeaModel {
    /**
     * <p>This parameter is required.</p>
     * 
     * <strong>example:</strong>
     * <p>BV0000000001</p>
     */
    @NameInMap("deviceSn")
    public String deviceSn;

    public static GetKanjianDeviceRequest build(java.util.Map<String, ?> map) throws Exception {
        GetKanjianDeviceRequest self = new GetKanjianDeviceRequest();
        return TeaModel.build(map, self);
    }

    public GetKanjianDeviceRequest setDeviceSn(String deviceSn) {
        this.deviceSn = deviceSn;
        return this;
    }
    public String getDeviceSn() {
        return this.deviceSn;
    }

}
