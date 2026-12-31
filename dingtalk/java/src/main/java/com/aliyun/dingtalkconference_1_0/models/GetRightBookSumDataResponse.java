// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkconference_1_0.models;

import com.aliyun.tea.*;

public class GetRightBookSumDataResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public GetRightBookSumDataResponseBody body;

    public static GetRightBookSumDataResponse build(java.util.Map<String, ?> map) throws Exception {
        GetRightBookSumDataResponse self = new GetRightBookSumDataResponse();
        return TeaModel.build(map, self);
    }

    public GetRightBookSumDataResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public GetRightBookSumDataResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public GetRightBookSumDataResponse setBody(GetRightBookSumDataResponseBody body) {
        this.body = body;
        return this;
    }
    public GetRightBookSumDataResponseBody getBody() {
        return this.body;
    }

}
