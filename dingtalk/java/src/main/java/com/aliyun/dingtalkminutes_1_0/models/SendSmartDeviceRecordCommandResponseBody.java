// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkminutes_1_0.models;

import com.aliyun.tea.*;

public class SendSmartDeviceRecordCommandResponseBody extends TeaModel {
    @NameInMap("result")
    public Object result;

    public static SendSmartDeviceRecordCommandResponseBody build(java.util.Map<String, ?> map) throws Exception {
        SendSmartDeviceRecordCommandResponseBody self = new SendSmartDeviceRecordCommandResponseBody();
        return TeaModel.build(map, self);
    }

    public SendSmartDeviceRecordCommandResponseBody setResult(Object result) {
        this.result = result;
        return this;
    }
    public Object getResult() {
        return this.result;
    }

}
