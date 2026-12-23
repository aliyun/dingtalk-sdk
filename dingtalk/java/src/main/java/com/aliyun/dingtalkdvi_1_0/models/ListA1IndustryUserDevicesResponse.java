// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkdvi_1_0.models;

import com.aliyun.tea.*;

public class ListA1IndustryUserDevicesResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public ListA1IndustryUserDevicesResponseBody body;

    public static ListA1IndustryUserDevicesResponse build(java.util.Map<String, ?> map) throws Exception {
        ListA1IndustryUserDevicesResponse self = new ListA1IndustryUserDevicesResponse();
        return TeaModel.build(map, self);
    }

    public ListA1IndustryUserDevicesResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public ListA1IndustryUserDevicesResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public ListA1IndustryUserDevicesResponse setBody(ListA1IndustryUserDevicesResponseBody body) {
        this.body = body;
        return this;
    }
    public ListA1IndustryUserDevicesResponseBody getBody() {
        return this.body;
    }

}
