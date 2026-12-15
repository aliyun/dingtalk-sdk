// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkbizfinance_2_0.models;

import com.aliyun.tea.*;

public class UpdateCurrencyRateResponseBody extends TeaModel {
    @NameInMap("success")
    public Boolean success;

    public static UpdateCurrencyRateResponseBody build(java.util.Map<String, ?> map) throws Exception {
        UpdateCurrencyRateResponseBody self = new UpdateCurrencyRateResponseBody();
        return TeaModel.build(map, self);
    }

    public UpdateCurrencyRateResponseBody setSuccess(Boolean success) {
        this.success = success;
        return this;
    }
    public Boolean getSuccess() {
        return this.success;
    }

}
