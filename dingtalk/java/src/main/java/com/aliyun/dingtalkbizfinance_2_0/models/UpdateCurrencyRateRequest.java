// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkbizfinance_2_0.models;

import com.aliyun.tea.*;

public class UpdateCurrencyRateRequest extends TeaModel {
    @NameInMap("code")
    public String code;

    @NameInMap("rate")
    public String rate;

    @NameInMap("type")
    public String type;

    public static UpdateCurrencyRateRequest build(java.util.Map<String, ?> map) throws Exception {
        UpdateCurrencyRateRequest self = new UpdateCurrencyRateRequest();
        return TeaModel.build(map, self);
    }

    public UpdateCurrencyRateRequest setCode(String code) {
        this.code = code;
        return this;
    }
    public String getCode() {
        return this.code;
    }

    public UpdateCurrencyRateRequest setRate(String rate) {
        this.rate = rate;
        return this;
    }
    public String getRate() {
        return this.rate;
    }

    public UpdateCurrencyRateRequest setType(String type) {
        this.type = type;
        return this;
    }
    public String getType() {
        return this.type;
    }

}
