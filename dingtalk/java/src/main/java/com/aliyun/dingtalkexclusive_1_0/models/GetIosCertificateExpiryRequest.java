// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkexclusive_1_0.models;

import com.aliyun.tea.*;

public class GetIosCertificateExpiryRequest extends TeaModel {
    @NameInMap("type")
    public Integer type;

    public static GetIosCertificateExpiryRequest build(java.util.Map<String, ?> map) throws Exception {
        GetIosCertificateExpiryRequest self = new GetIosCertificateExpiryRequest();
        return TeaModel.build(map, self);
    }

    public GetIosCertificateExpiryRequest setType(Integer type) {
        this.type = type;
        return this;
    }
    public Integer getType() {
        return this.type;
    }

}
