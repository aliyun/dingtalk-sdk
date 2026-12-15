// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkminutes_1_0.models;

import com.aliyun.tea.*;

public class UpdateNextDeviceRecordTaskAttributesResponseBody extends TeaModel {
    @NameInMap("success")
    public Boolean success;

    public static UpdateNextDeviceRecordTaskAttributesResponseBody build(java.util.Map<String, ?> map) throws Exception {
        UpdateNextDeviceRecordTaskAttributesResponseBody self = new UpdateNextDeviceRecordTaskAttributesResponseBody();
        return TeaModel.build(map, self);
    }

    public UpdateNextDeviceRecordTaskAttributesResponseBody setSuccess(Boolean success) {
        this.success = success;
        return this;
    }
    public Boolean getSuccess() {
        return this.success;
    }

}
