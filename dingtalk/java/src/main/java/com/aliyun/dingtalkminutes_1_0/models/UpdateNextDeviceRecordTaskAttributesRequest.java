// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkminutes_1_0.models;

import com.aliyun.tea.*;

public class UpdateNextDeviceRecordTaskAttributesRequest extends TeaModel {
    @NameInMap("attributes")
    public java.util.Map<String, String> attributes;

    /**
     * <p>This parameter is required.</p>
     */
    @NameInMap("sn")
    public String sn;

    public static UpdateNextDeviceRecordTaskAttributesRequest build(java.util.Map<String, ?> map) throws Exception {
        UpdateNextDeviceRecordTaskAttributesRequest self = new UpdateNextDeviceRecordTaskAttributesRequest();
        return TeaModel.build(map, self);
    }

    public UpdateNextDeviceRecordTaskAttributesRequest setAttributes(java.util.Map<String, String> attributes) {
        this.attributes = attributes;
        return this;
    }
    public java.util.Map<String, String> getAttributes() {
        return this.attributes;
    }

    public UpdateNextDeviceRecordTaskAttributesRequest setSn(String sn) {
        this.sn = sn;
        return this;
    }
    public String getSn() {
        return this.sn;
    }

}
