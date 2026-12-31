<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0;

use AlibabaCloud\OpenApiUtil\OpenApiUtilClient;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\AddFinanceEnterpriseAccountHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\AddFinanceEnterpriseAccountRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\AddFinanceEnterpriseAccountResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\AddRetentionRecordHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\AddRetentionRecordRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\AddRetentionRecordResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\AiVoucherHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\AiVoucherRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\AiVoucherResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\BankGatewayInvokeHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\BankGatewayInvokeRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\BankGatewayInvokeResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\BatchDeleteReceiptHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\BatchDeleteReceiptRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\BatchDeleteReceiptResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\BatchQueryOrgInvoiceUrlHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\BatchQueryOrgInvoiceUrlRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\BatchQueryOrgInvoiceUrlResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\BatchQueryPaymentRecallFileHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\BatchQueryPaymentRecallFileRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\BatchQueryPaymentRecallFileResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\BatchQueryPaymentStatusForLinkHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\BatchQueryPaymentStatusForLinkRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\BatchQueryPaymentStatusForLinkResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\BatchSyncBankReceiptHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\BatchSyncBankReceiptRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\BatchSyncBankReceiptResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\CancelSignEnterpriseAccountHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\CancelSignEnterpriseAccountRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\CancelSignEnterpriseAccountResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\CheckVoucherStatusHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\CheckVoucherStatusRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\CheckVoucherStatusResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\ConfirmPaymentOrderHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\ConfirmPaymentOrderRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\ConfirmPaymentOrderResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\CreateBatchPaymentWaitPayOrderHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\CreateBatchPaymentWaitPayOrderRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\CreateBatchPaymentWaitPayOrderResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\CreateCollectionOrderHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\CreateCollectionOrderRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\CreateCollectionOrderResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\CreatePayableReceiptHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\CreatePayableReceiptRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\CreatePayableReceiptResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\CreatePaymentOrderHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\CreatePaymentOrderRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\CreatePaymentOrderResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\DeleteCompanyHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\DeleteCompanyRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\DeleteCompanyResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\DeleteEnterpriseAccountHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\DeleteEnterpriseAccountRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\DeleteEnterpriseAccountResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\DeleteProcessInstanceHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\DeleteProcessInstanceRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\DeleteProcessInstanceResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\DeleteWorkflowInstanceHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\DeleteWorkflowInstanceRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\DeleteWorkflowInstanceResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\EnableCompanyHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\EnableCompanyRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\EnableCompanyResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\EnableEnterpriseAccountHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\EnableEnterpriseAccountRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\EnableEnterpriseAccountResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\GetCategoryHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\GetCategoryRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\GetCategoryResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\GetDefineDataHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\GetDefineDataRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\GetDefineDataResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\GetDefineHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\GetDefineRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\GetDefineResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\GetFinanceAccountHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\GetFinanceAccountRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\GetFinanceAccountResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\GetProjectHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\GetProjectRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\GetProjectResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\GetReceiptHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\GetReceiptRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\GetReceiptResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\GetSupplierHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\GetSupplierRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\GetSupplierResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\IssueInvoiceWithOrderHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\IssueInvoiceWithOrderRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\IssueInvoiceWithOrderResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\LinkCommonInvokeHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\LinkCommonInvokeRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\LinkCommonInvokeResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\OrderBillingHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\OrderBillingRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\OrderBillingResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\PageQueryCorpPayAccountsHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\PageQueryCorpPayAccountsRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\PageQueryCorpPayAccountsResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryAccountTradeByPageHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryAccountTradeByPageRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryAccountTradeByPageResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryAlipayUserIdHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryAlipayUserIdRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryAlipayUserIdResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryAttachmentHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryAttachmentRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryAttachmentResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryBankHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryBankRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryBankResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryBranchHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryBranchRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryBranchResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryCategoryByPageHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryCategoryByPageRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryCategoryByPageResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryCityHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryCityRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryCityResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryCollectionClaimTradesHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryCollectionClaimTradesRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryCollectionClaimTradesResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryCollectionInfoListHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryCollectionInfoListRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryCollectionInfoListResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryCollectionOrderHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryCollectionOrderRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryCollectionOrderResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryCorpScaleHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryCorpScaleRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryCorpScaleResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryCorpScaleShrinkRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryCustomerByPageHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryCustomerByPageRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryCustomerByPageResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryEnterpriseAccountByPageHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryEnterpriseAccountByPageRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryEnterpriseAccountByPageResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryEnterpriseAccountSignUrlHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryEnterpriseAccountSignUrlRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryEnterpriseAccountSignUrlResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryEnterpriseCodeOpenDetailHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryEnterpriseCodeOpenDetailRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryEnterpriseCodeOpenDetailResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryInstancePaymentOrderDetailHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryInstancePaymentOrderDetailRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryInstancePaymentOrderDetailResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryInvoiceTransferDataHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryInvoiceTransferDataRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryInvoiceTransferDataResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryInvoiceTransferDataShrinkRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryPaymentBenefitClientIdHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryPaymentBenefitClientIdRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryPaymentBenefitClientIdResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryPaymentBenefitHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryPaymentBenefitRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryPaymentBenefitResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryPaymentOrderDetailHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryPaymentOrderDetailRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryPaymentOrderDetailResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryPaymentOrderDetailShrinkRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryPaymentRecallFileHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryPaymentRecallFileRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryPaymentRecallFileResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryPaymentRecallFileVTwoHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryPaymentRecallFileVTwoRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryPaymentRecallFileVTwoResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryPaymentStatusHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryPaymentStatusRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryPaymentStatusResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryPermissionUserIdsHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryPermissionUserIdsRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryPermissionUserIdsResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryProductByPageHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryProductByPageRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryProductByPageResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryProjectByPageHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryProjectByPageRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryProjectByPageResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryProvinceHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryProvinceRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryProvinceResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryReceiptForInvoiceHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryReceiptForInvoiceRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryReceiptForInvoiceResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryReceiptsByPageHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryReceiptsByPageRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryReceiptsByPageResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryReceiptsByPageShrinkRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QuerySupplierByPageHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QuerySupplierByPageRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QuerySupplierByPageResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryUseNewInvoiceAppHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryUseNewInvoiceAppRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryUseNewInvoiceAppResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryUserRoleListHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryUserRoleListRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\QueryUserRoleListResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\SignEnterpriseAccountHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\SignEnterpriseAccountRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\SignEnterpriseAccountResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\SyncReceiptRecallHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\SyncReceiptRecallRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\SyncReceiptRecallResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\UpdateAuxiliaryStatusHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\UpdateAuxiliaryStatusRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\UpdateAuxiliaryStatusResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\UpdateCurrencyRateHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\UpdateCurrencyRateRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\UpdateCurrencyRateResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\UpdateFinanceEnterpriseAccountHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\UpdateFinanceEnterpriseAccountRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\UpdateFinanceEnterpriseAccountResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\UpdateInstanceOrderInfoHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\UpdateInstanceOrderInfoRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\UpdateInstanceOrderInfoResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\UpdateInstanceOrderInfoShrinkRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\UpdateInvoiceDataTransferDoneHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\UpdateInvoiceDataTransferDoneRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\UpdateInvoiceDataTransferDoneResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\UpdateInvoiceUrlHeaders;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\UpdateInvoiceUrlRequest;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\UpdateInvoiceUrlResponse;
use AlibabaCloud\SDK\Dingtalk\Vbizfinance_2_0\Models\UpdateInvoiceUrlShrinkRequest;
use AlibabaCloud\Tea\Utils\Utils;
use AlibabaCloud\Tea\Utils\Utils\RuntimeOptions;
use Darabonba\GatewayDingTalk\Client;
use Darabonba\OpenApi\Models\OpenApiRequest;
use Darabonba\OpenApi\Models\Params;
use Darabonba\OpenApi\OpenApiClient;

class Dingtalk extends OpenApiClient
{
    public function __construct($config)
    {
        parent::__construct($config);
        $this->_productId = 'dingtalk';
        $gatewayClient = new Client();
        $this->_spi = $gatewayClient;
        $this->_endpointRule = '';
        if (Utils::empty_($this->_endpoint)) {
            $this->_endpoint = 'api.dingtalk.com';
        }
    }

    /**
     * @summary 新增智能财务的企业账户
     *  *
     * @param AddFinanceEnterpriseAccountRequest $request AddFinanceEnterpriseAccountRequest
     * @param AddFinanceEnterpriseAccountHeaders $headers AddFinanceEnterpriseAccountHeaders
     * @param RuntimeOptions                     $runtime runtime options for this request RuntimeOptions
     *
     * @return AddFinanceEnterpriseAccountResponse AddFinanceEnterpriseAccountResponse
     */
    public function addFinanceEnterpriseAccountWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->accountName)) {
            $body['accountName'] = $request->accountName;
        }
        if (!Utils::isUnset($request->accountType)) {
            $body['accountType'] = $request->accountType;
        }
        if (!Utils::isUnset($request->bankCardNo)) {
            $body['bankCardNo'] = $request->bankCardNo;
        }
        if (!Utils::isUnset($request->bankCode)) {
            $body['bankCode'] = $request->bankCode;
        }
        if (!Utils::isUnset($request->bankName)) {
            $body['bankName'] = $request->bankName;
        }
        if (!Utils::isUnset($request->city)) {
            $body['city'] = $request->city;
        }
        if (!Utils::isUnset($request->description)) {
            $body['description'] = $request->description;
        }
        if (!Utils::isUnset($request->officialName)) {
            $body['officialName'] = $request->officialName;
        }
        if (!Utils::isUnset($request->officialNumber)) {
            $body['officialNumber'] = $request->officialNumber;
        }
        if (!Utils::isUnset($request->province)) {
            $body['province'] = $request->province;
        }
        if (!Utils::isUnset($request->taxNature)) {
            $body['taxNature'] = $request->taxNature;
        }
        if (!Utils::isUnset($request->taxNo)) {
            $body['taxNo'] = $request->taxNo;
        }
        if (!Utils::isUnset($request->userId)) {
            $body['userId'] = $request->userId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'AddFinanceEnterpriseAccount',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/enterpriseAccounts',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return AddFinanceEnterpriseAccountResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 新增智能财务的企业账户
     *  *
     * @param AddFinanceEnterpriseAccountRequest $request AddFinanceEnterpriseAccountRequest
     *
     * @return AddFinanceEnterpriseAccountResponse AddFinanceEnterpriseAccountResponse
     */
    public function addFinanceEnterpriseAccount($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new AddFinanceEnterpriseAccountHeaders([]);

        return $this->addFinanceEnterpriseAccountWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 留资上报
     *  *
     * @param AddRetentionRecordRequest $request AddRetentionRecordRequest
     * @param AddRetentionRecordHeaders $headers AddRetentionRecordHeaders
     * @param RuntimeOptions            $runtime runtime options for this request RuntimeOptions
     *
     * @return AddRetentionRecordResponse AddRetentionRecordResponse
     */
    public function addRetentionRecordWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->mobile)) {
            $query['mobile'] = $request->mobile;
        }
        if (!Utils::isUnset($request->stateCode)) {
            $query['stateCode'] = $request->stateCode;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'AddRetentionRecord',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/retentionRecord',
            'method' => 'PUT',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return AddRetentionRecordResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 留资上报
     *  *
     * @param AddRetentionRecordRequest $request AddRetentionRecordRequest
     *
     * @return AddRetentionRecordResponse AddRetentionRecordResponse
     */
    public function addRetentionRecord($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new AddRetentionRecordHeaders([]);

        return $this->addRetentionRecordWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 调用大模型生成ai凭证
     *  *
     * @param AiVoucherRequest $request AiVoucherRequest
     * @param AiVoucherHeaders $headers AiVoucherHeaders
     * @param RuntimeOptions   $runtime runtime options for this request RuntimeOptions
     *
     * @return AiVoucherResponse AiVoucherResponse
     */
    public function aiVoucherWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->chatMessages)) {
            $body['chatMessages'] = $request->chatMessages;
        }
        if (!Utils::isUnset($request->enableThinking)) {
            $body['enableThinking'] = $request->enableThinking;
        }
        if (!Utils::isUnset($request->extendInfo)) {
            $body['extendInfo'] = $request->extendInfo;
        }
        if (!Utils::isUnset($request->prompt)) {
            $body['prompt'] = $request->prompt;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'AiVoucher',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/aiVoucher/execute',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return AiVoucherResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 调用大模型生成ai凭证
     *  *
     * @param AiVoucherRequest $request AiVoucherRequest
     *
     * @return AiVoucherResponse AiVoucherResponse
     */
    public function aiVoucher($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new AiVoucherHeaders([]);

        return $this->aiVoucherWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 银行接入层通用接口
     *  *
     * @param BankGatewayInvokeRequest $request BankGatewayInvokeRequest
     * @param BankGatewayInvokeHeaders $headers BankGatewayInvokeHeaders
     * @param RuntimeOptions           $runtime runtime options for this request RuntimeOptions
     *
     * @return BankGatewayInvokeResponse BankGatewayInvokeResponse
     */
    public function bankGatewayInvokeWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->actionType)) {
            $body['actionType'] = $request->actionType;
        }
        if (!Utils::isUnset($request->inputData)) {
            $body['inputData'] = $request->inputData;
        }
        if (!Utils::isUnset($request->url)) {
            $body['url'] = $request->url;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'BankGatewayInvoke',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/bankGateways/invoke',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return BankGatewayInvokeResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 银行接入层通用接口
     *  *
     * @param BankGatewayInvokeRequest $request BankGatewayInvokeRequest
     *
     * @return BankGatewayInvokeResponse BankGatewayInvokeResponse
     */
    public function bankGatewayInvoke($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new BankGatewayInvokeHeaders([]);

        return $this->bankGatewayInvokeWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 批量删除智能财务单据
     *  *
     * @param BatchDeleteReceiptRequest $request BatchDeleteReceiptRequest
     * @param BatchDeleteReceiptHeaders $headers BatchDeleteReceiptHeaders
     * @param RuntimeOptions            $runtime runtime options for this request RuntimeOptions
     *
     * @return BatchDeleteReceiptResponse BatchDeleteReceiptResponse
     */
    public function batchDeleteReceiptWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->instanceIdList)) {
            $body['instanceIdList'] = $request->instanceIdList;
        }
        if (!Utils::isUnset($request->operator)) {
            $body['operator'] = $request->operator;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'BatchDeleteReceipt',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/instances/remove',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return BatchDeleteReceiptResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 批量删除智能财务单据
     *  *
     * @param BatchDeleteReceiptRequest $request BatchDeleteReceiptRequest
     *
     * @return BatchDeleteReceiptResponse BatchDeleteReceiptResponse
     */
    public function batchDeleteReceipt($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new BatchDeleteReceiptHeaders([]);

        return $this->batchDeleteReceiptWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 批量查询企业票池发票下载链接
     *  *
     * @param BatchQueryOrgInvoiceUrlRequest $request BatchQueryOrgInvoiceUrlRequest
     * @param BatchQueryOrgInvoiceUrlHeaders $headers BatchQueryOrgInvoiceUrlHeaders
     * @param RuntimeOptions                 $runtime runtime options for this request RuntimeOptions
     *
     * @return BatchQueryOrgInvoiceUrlResponse BatchQueryOrgInvoiceUrlResponse
     */
    public function batchQueryOrgInvoiceUrlWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->companyCode)) {
            $body['companyCode'] = $request->companyCode;
        }
        if (!Utils::isUnset($request->invoiceKeyVOList)) {
            $body['invoiceKeyVOList'] = $request->invoiceKeyVOList;
        }
        if (!Utils::isUnset($request->operator)) {
            $body['operator'] = $request->operator;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'BatchQueryOrgInvoiceUrl',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/invoices/urls/batchQuery',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return BatchQueryOrgInvoiceUrlResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 批量查询企业票池发票下载链接
     *  *
     * @param BatchQueryOrgInvoiceUrlRequest $request BatchQueryOrgInvoiceUrlRequest
     *
     * @return BatchQueryOrgInvoiceUrlResponse BatchQueryOrgInvoiceUrlResponse
     */
    public function batchQueryOrgInvoiceUrl($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new BatchQueryOrgInvoiceUrlHeaders([]);

        return $this->batchQueryOrgInvoiceUrlWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 批量查询支付回单文件
     *  *
     * @param BatchQueryPaymentRecallFileRequest $request BatchQueryPaymentRecallFileRequest
     * @param BatchQueryPaymentRecallFileHeaders $headers BatchQueryPaymentRecallFileHeaders
     * @param RuntimeOptions                     $runtime runtime options for this request RuntimeOptions
     *
     * @return BatchQueryPaymentRecallFileResponse BatchQueryPaymentRecallFileResponse
     */
    public function batchQueryPaymentRecallFileWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->detailIdList)) {
            $body['detailIdList'] = $request->detailIdList;
        }
        if (!Utils::isUnset($request->operator)) {
            $body['operator'] = $request->operator;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'BatchQueryPaymentRecallFile',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/payments/recallFiles/batchQuery',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return BatchQueryPaymentRecallFileResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 批量查询支付回单文件
     *  *
     * @param BatchQueryPaymentRecallFileRequest $request BatchQueryPaymentRecallFileRequest
     *
     * @return BatchQueryPaymentRecallFileResponse BatchQueryPaymentRecallFileResponse
     */
    public function batchQueryPaymentRecallFile($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new BatchQueryPaymentRecallFileHeaders([]);

        return $this->batchQueryPaymentRecallFileWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 批量支付单据状态查询
     *  *
     * @param BatchQueryPaymentStatusForLinkRequest $request BatchQueryPaymentStatusForLinkRequest
     * @param BatchQueryPaymentStatusForLinkHeaders $headers BatchQueryPaymentStatusForLinkHeaders
     * @param RuntimeOptions                        $runtime runtime options for this request RuntimeOptions
     *
     * @return BatchQueryPaymentStatusForLinkResponse BatchQueryPaymentStatusForLinkResponse
     */
    public function batchQueryPaymentStatusForLinkWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->corpId)) {
            $query['corpId'] = $request->corpId;
        }
        if (!Utils::isUnset($request->instanceId)) {
            $query['instanceId'] = $request->instanceId;
        }
        if (!Utils::isUnset($request->userId)) {
            $query['userId'] = $request->userId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'BatchQueryPaymentStatusForLink',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/batchQueryPaymentStatus',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return BatchQueryPaymentStatusForLinkResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 批量支付单据状态查询
     *  *
     * @param BatchQueryPaymentStatusForLinkRequest $request BatchQueryPaymentStatusForLinkRequest
     *
     * @return BatchQueryPaymentStatusForLinkResponse BatchQueryPaymentStatusForLinkResponse
     */
    public function batchQueryPaymentStatusForLink($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new BatchQueryPaymentStatusForLinkHeaders([]);

        return $this->batchQueryPaymentStatusForLinkWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 批量同步银行回单
     *  *
     * @param BatchSyncBankReceiptRequest $request BatchSyncBankReceiptRequest
     * @param BatchSyncBankReceiptHeaders $headers BatchSyncBankReceiptHeaders
     * @param RuntimeOptions              $runtime runtime options for this request RuntimeOptions
     *
     * @return BatchSyncBankReceiptResponse BatchSyncBankReceiptResponse
     */
    public function batchSyncBankReceiptWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => Utils::toArray($request->body),
        ]);
        $params = new Params([
            'action' => 'BatchSyncBankReceipt',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/receipts/batchSync',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return BatchSyncBankReceiptResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 批量同步银行回单
     *  *
     * @param BatchSyncBankReceiptRequest $request BatchSyncBankReceiptRequest
     *
     * @return BatchSyncBankReceiptResponse BatchSyncBankReceiptResponse
     */
    public function batchSyncBankReceipt($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new BatchSyncBankReceiptHeaders([]);

        return $this->batchSyncBankReceiptWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 已签约的企业账户解约
     *  *
     * @param CancelSignEnterpriseAccountRequest $request CancelSignEnterpriseAccountRequest
     * @param CancelSignEnterpriseAccountHeaders $headers CancelSignEnterpriseAccountHeaders
     * @param RuntimeOptions                     $runtime runtime options for this request RuntimeOptions
     *
     * @return CancelSignEnterpriseAccountResponse CancelSignEnterpriseAccountResponse
     */
    public function cancelSignEnterpriseAccountWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->accountCode)) {
            $query['accountCode'] = $request->accountCode;
        }
        if (!Utils::isUnset($request->userId)) {
            $query['userId'] = $request->userId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'CancelSignEnterpriseAccount',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/enterpriseAccounts/cancelSign',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return CancelSignEnterpriseAccountResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 已签约的企业账户解约
     *  *
     * @param CancelSignEnterpriseAccountRequest $request CancelSignEnterpriseAccountRequest
     *
     * @return CancelSignEnterpriseAccountResponse CancelSignEnterpriseAccountResponse
     */
    public function cancelSignEnterpriseAccount($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new CancelSignEnterpriseAccountHeaders([]);

        return $this->cancelSignEnterpriseAccountWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查验发票是否生成凭证
     *  *
     * @param CheckVoucherStatusRequest $request CheckVoucherStatusRequest
     * @param CheckVoucherStatusHeaders $headers CheckVoucherStatusHeaders
     * @param RuntimeOptions            $runtime runtime options for this request RuntimeOptions
     *
     * @return CheckVoucherStatusResponse CheckVoucherStatusResponse
     */
    public function checkVoucherStatusWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->companyCode)) {
            $body['companyCode'] = $request->companyCode;
        }
        if (!Utils::isUnset($request->endTime)) {
            $body['endTime'] = $request->endTime;
        }
        if (!Utils::isUnset($request->financeType)) {
            $body['financeType'] = $request->financeType;
        }
        if (!Utils::isUnset($request->invoiceCode)) {
            $body['invoiceCode'] = $request->invoiceCode;
        }
        if (!Utils::isUnset($request->invoiceNo)) {
            $body['invoiceNo'] = $request->invoiceNo;
        }
        if (!Utils::isUnset($request->pageNumber)) {
            $body['pageNumber'] = $request->pageNumber;
        }
        if (!Utils::isUnset($request->pageSize)) {
            $body['pageSize'] = $request->pageSize;
        }
        if (!Utils::isUnset($request->startTime)) {
            $body['startTime'] = $request->startTime;
        }
        if (!Utils::isUnset($request->taxNo)) {
            $body['taxNo'] = $request->taxNo;
        }
        if (!Utils::isUnset($request->verifyStatus)) {
            $body['verifyStatus'] = $request->verifyStatus;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'CheckVoucherStatus',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/invoices/checkVoucherStatus/query',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return CheckVoucherStatusResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查验发票是否生成凭证
     *  *
     * @param CheckVoucherStatusRequest $request CheckVoucherStatusRequest
     *
     * @return CheckVoucherStatusResponse CheckVoucherStatusResponse
     */
    public function checkVoucherStatus($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new CheckVoucherStatusHeaders([]);

        return $this->checkVoucherStatusWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取唤起智能财务收银台的地址
     *  *
     * @param ConfirmPaymentOrderRequest $request ConfirmPaymentOrderRequest
     * @param ConfirmPaymentOrderHeaders $headers ConfirmPaymentOrderHeaders
     * @param RuntimeOptions             $runtime runtime options for this request RuntimeOptions
     *
     * @return ConfirmPaymentOrderResponse ConfirmPaymentOrderResponse
     */
    public function confirmPaymentOrderWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->outBizNoList)) {
            $body['outBizNoList'] = $request->outBizNoList;
        }
        if (!Utils::isUnset($request->userId)) {
            $body['userId'] = $request->userId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'ConfirmPaymentOrder',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/payments/confirm',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return ConfirmPaymentOrderResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取唤起智能财务收银台的地址
     *  *
     * @param ConfirmPaymentOrderRequest $request ConfirmPaymentOrderRequest
     *
     * @return ConfirmPaymentOrderResponse ConfirmPaymentOrderResponse
     */
    public function confirmPaymentOrder($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new ConfirmPaymentOrderHeaders([]);

        return $this->confirmPaymentOrderWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 批量创单对外开放接口
     *  *
     * @param CreateBatchPaymentWaitPayOrderRequest $request CreateBatchPaymentWaitPayOrderRequest
     * @param CreateBatchPaymentWaitPayOrderHeaders $headers CreateBatchPaymentWaitPayOrderHeaders
     * @param RuntimeOptions                        $runtime runtime options for this request RuntimeOptions
     *
     * @return CreateBatchPaymentWaitPayOrderResponse CreateBatchPaymentWaitPayOrderResponse
     */
    public function createBatchPaymentWaitPayOrderWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->orgId)) {
            $body['orgId'] = $request->orgId;
        }
        if (!Utils::isUnset($request->outBizNo)) {
            $body['outBizNo'] = $request->outBizNo;
        }
        if (!Utils::isUnset($request->payerAccountDTO)) {
            $body['payerAccountDTO'] = $request->payerAccountDTO;
        }
        if (!Utils::isUnset($request->paymentDetailList)) {
            $body['paymentDetailList'] = $request->paymentDetailList;
        }
        if (!Utils::isUnset($request->paymentOrderTitle)) {
            $body['paymentOrderTitle'] = $request->paymentOrderTitle;
        }
        if (!Utils::isUnset($request->paymentUserId)) {
            $body['paymentUserId'] = $request->paymentUserId;
        }
        if (!Utils::isUnset($request->remark)) {
            $body['remark'] = $request->remark;
        }
        if (!Utils::isUnset($request->usage)) {
            $body['usage'] = $request->usage;
        }
        if (!Utils::isUnset($request->userId)) {
            $body['userId'] = $request->userId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'CreateBatchPaymentWaitPayOrder',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/createBatchPaymentOrder',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return CreateBatchPaymentWaitPayOrderResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 批量创单对外开放接口
     *  *
     * @param CreateBatchPaymentWaitPayOrderRequest $request CreateBatchPaymentWaitPayOrderRequest
     *
     * @return CreateBatchPaymentWaitPayOrderResponse CreateBatchPaymentWaitPayOrderResponse
     */
    public function createBatchPaymentWaitPayOrder($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new CreateBatchPaymentWaitPayOrderHeaders([]);

        return $this->createBatchPaymentWaitPayOrderWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 创建收款订单
     *  *
     * @param CreateCollectionOrderRequest $request CreateCollectionOrderRequest
     * @param CreateCollectionOrderHeaders $headers CreateCollectionOrderHeaders
     * @param RuntimeOptions               $runtime runtime options for this request RuntimeOptions
     *
     * @return CreateCollectionOrderResponse CreateCollectionOrderResponse
     */
    public function createCollectionOrderWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->amount)) {
            $query['amount'] = $request->amount;
        }
        if (!Utils::isUnset($request->collectionInfoId)) {
            $query['collectionInfoId'] = $request->collectionInfoId;
        }
        if (!Utils::isUnset($request->instanceId)) {
            $query['instanceId'] = $request->instanceId;
        }
        if (!Utils::isUnset($request->remark)) {
            $query['remark'] = $request->remark;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'CreateCollectionOrder',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/me/collections/orders',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return CreateCollectionOrderResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 创建收款订单
     *  *
     * @param CreateCollectionOrderRequest $request CreateCollectionOrderRequest
     *
     * @return CreateCollectionOrderResponse CreateCollectionOrderResponse
     */
    public function createCollectionOrder($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new CreateCollectionOrderHeaders([]);

        return $this->createCollectionOrderWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 创建应付单
     *  *
     * @param CreatePayableReceiptRequest $request CreatePayableReceiptRequest
     * @param CreatePayableReceiptHeaders $headers CreatePayableReceiptHeaders
     * @param RuntimeOptions              $runtime runtime options for this request RuntimeOptions
     *
     * @return CreatePayableReceiptResponse CreatePayableReceiptResponse
     */
    public function createPayableReceiptWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->receipt)) {
            $body['receipt'] = $request->receipt;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'CreatePayableReceipt',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/createArapReceipt',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return CreatePayableReceiptResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 创建应付单
     *  *
     * @param CreatePayableReceiptRequest $request CreatePayableReceiptRequest
     *
     * @return CreatePayableReceiptResponse CreatePayableReceiptResponse
     */
    public function createPayableReceipt($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new CreatePayableReceiptHeaders([]);

        return $this->createPayableReceiptWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 创建智能财务待支付订单
     *  *
     * @param CreatePaymentOrderRequest $request CreatePaymentOrderRequest
     * @param CreatePaymentOrderHeaders $headers CreatePaymentOrderHeaders
     * @param RuntimeOptions            $runtime runtime options for this request RuntimeOptions
     *
     * @return CreatePaymentOrderResponse CreatePaymentOrderResponse
     */
    public function createPaymentOrderWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->amount)) {
            $body['amount'] = $request->amount;
        }
        if (!Utils::isUnset($request->expireTime)) {
            $body['expireTime'] = $request->expireTime;
        }
        if (!Utils::isUnset($request->outBizNo)) {
            $body['outBizNo'] = $request->outBizNo;
        }
        if (!Utils::isUnset($request->payeeAccountDTO)) {
            $body['payeeAccountDTO'] = $request->payeeAccountDTO;
        }
        if (!Utils::isUnset($request->payerAccountDTO)) {
            $body['payerAccountDTO'] = $request->payerAccountDTO;
        }
        if (!Utils::isUnset($request->paymentOrderTitle)) {
            $body['paymentOrderTitle'] = $request->paymentOrderTitle;
        }
        if (!Utils::isUnset($request->remark)) {
            $body['remark'] = $request->remark;
        }
        if (!Utils::isUnset($request->usage)) {
            $body['usage'] = $request->usage;
        }
        if (!Utils::isUnset($request->userId)) {
            $body['userId'] = $request->userId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'CreatePaymentOrder',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/payments/orders',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return CreatePaymentOrderResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 创建智能财务待支付订单
     *  *
     * @param CreatePaymentOrderRequest $request CreatePaymentOrderRequest
     *
     * @return CreatePaymentOrderResponse CreatePaymentOrderResponse
     */
    public function createPaymentOrder($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new CreatePaymentOrderHeaders([]);

        return $this->createPaymentOrderWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 停用企业主体
     *  *
     * @param DeleteCompanyRequest $request DeleteCompanyRequest
     * @param DeleteCompanyHeaders $headers DeleteCompanyHeaders
     * @param RuntimeOptions       $runtime runtime options for this request RuntimeOptions
     *
     * @return DeleteCompanyResponse DeleteCompanyResponse
     */
    public function deleteCompanyWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->companyCode)) {
            $query['companyCode'] = $request->companyCode;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'DeleteCompany',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/companies/delete',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return DeleteCompanyResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 停用企业主体
     *  *
     * @param DeleteCompanyRequest $request DeleteCompanyRequest
     *
     * @return DeleteCompanyResponse DeleteCompanyResponse
     */
    public function deleteCompany($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new DeleteCompanyHeaders([]);

        return $this->deleteCompanyWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 停用企业账户
     *  *
     * @param DeleteEnterpriseAccountRequest $request DeleteEnterpriseAccountRequest
     * @param DeleteEnterpriseAccountHeaders $headers DeleteEnterpriseAccountHeaders
     * @param RuntimeOptions                 $runtime runtime options for this request RuntimeOptions
     *
     * @return DeleteEnterpriseAccountResponse DeleteEnterpriseAccountResponse
     */
    public function deleteEnterpriseAccountWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->accountCode)) {
            $body['accountCode'] = $request->accountCode;
        }
        if (!Utils::isUnset($request->userId)) {
            $body['userId'] = $request->userId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'DeleteEnterpriseAccount',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/enterpriseAccounts/delete',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return DeleteEnterpriseAccountResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 停用企业账户
     *  *
     * @param DeleteEnterpriseAccountRequest $request DeleteEnterpriseAccountRequest
     *
     * @return DeleteEnterpriseAccountResponse DeleteEnterpriseAccountResponse
     */
    public function deleteEnterpriseAccount($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new DeleteEnterpriseAccountHeaders([]);

        return $this->deleteEnterpriseAccountWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 删除智能财务OA审批单，有权限控制
     *  *
     * @param DeleteProcessInstanceRequest $request DeleteProcessInstanceRequest
     * @param DeleteProcessInstanceHeaders $headers DeleteProcessInstanceHeaders
     * @param RuntimeOptions               $runtime runtime options for this request RuntimeOptions
     *
     * @return DeleteProcessInstanceResponse DeleteProcessInstanceResponse
     */
    public function deleteProcessInstanceWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->instanceId)) {
            $query['instanceId'] = $request->instanceId;
        }
        if (!Utils::isUnset($request->userId)) {
            $query['userId'] = $request->userId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'DeleteProcessInstance',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/processInstance/delete',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return DeleteProcessInstanceResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 删除智能财务OA审批单，有权限控制
     *  *
     * @param DeleteProcessInstanceRequest $request DeleteProcessInstanceRequest
     *
     * @return DeleteProcessInstanceResponse DeleteProcessInstanceResponse
     */
    public function deleteProcessInstance($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new DeleteProcessInstanceHeaders([]);

        return $this->deleteProcessInstanceWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 删除工作流流程实例
     *  *
     * @param DeleteWorkflowInstanceRequest $request DeleteWorkflowInstanceRequest
     * @param DeleteWorkflowInstanceHeaders $headers DeleteWorkflowInstanceHeaders
     * @param RuntimeOptions                $runtime runtime options for this request RuntimeOptions
     *
     * @return DeleteWorkflowInstanceResponse DeleteWorkflowInstanceResponse
     */
    public function deleteWorkflowInstanceWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->instanceId)) {
            $query['instanceId'] = $request->instanceId;
        }
        if (!Utils::isUnset($request->userId)) {
            $query['userId'] = $request->userId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'DeleteWorkflowInstance',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/workflowInstance/delete',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return DeleteWorkflowInstanceResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 删除工作流流程实例
     *  *
     * @param DeleteWorkflowInstanceRequest $request DeleteWorkflowInstanceRequest
     *
     * @return DeleteWorkflowInstanceResponse DeleteWorkflowInstanceResponse
     */
    public function deleteWorkflowInstance($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new DeleteWorkflowInstanceHeaders([]);

        return $this->deleteWorkflowInstanceWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 启用企业主体
     *  *
     * @param EnableCompanyRequest $request EnableCompanyRequest
     * @param EnableCompanyHeaders $headers EnableCompanyHeaders
     * @param RuntimeOptions       $runtime runtime options for this request RuntimeOptions
     *
     * @return EnableCompanyResponse EnableCompanyResponse
     */
    public function enableCompanyWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->companyCode)) {
            $query['companyCode'] = $request->companyCode;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'EnableCompany',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/companies/enable',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return EnableCompanyResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 启用企业主体
     *  *
     * @param EnableCompanyRequest $request EnableCompanyRequest
     *
     * @return EnableCompanyResponse EnableCompanyResponse
     */
    public function enableCompany($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new EnableCompanyHeaders([]);

        return $this->enableCompanyWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 启用企业账户
     *  *
     * @param EnableEnterpriseAccountRequest $request EnableEnterpriseAccountRequest
     * @param EnableEnterpriseAccountHeaders $headers EnableEnterpriseAccountHeaders
     * @param RuntimeOptions                 $runtime runtime options for this request RuntimeOptions
     *
     * @return EnableEnterpriseAccountResponse EnableEnterpriseAccountResponse
     */
    public function enableEnterpriseAccountWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->accountCode)) {
            $body['accountCode'] = $request->accountCode;
        }
        if (!Utils::isUnset($request->userId)) {
            $body['userId'] = $request->userId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'EnableEnterpriseAccount',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/enterpriseAccounts/enable',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return EnableEnterpriseAccountResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 启用企业账户
     *  *
     * @param EnableEnterpriseAccountRequest $request EnableEnterpriseAccountRequest
     *
     * @return EnableEnterpriseAccountResponse EnableEnterpriseAccountResponse
     */
    public function enableEnterpriseAccount($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new EnableEnterpriseAccountHeaders([]);

        return $this->enableEnterpriseAccountWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取费用类别
     *  *
     * @param GetCategoryRequest $request GetCategoryRequest
     * @param GetCategoryHeaders $headers GetCategoryHeaders
     * @param RuntimeOptions     $runtime runtime options for this request RuntimeOptions
     *
     * @return GetCategoryResponse GetCategoryResponse
     */
    public function getCategoryWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->code)) {
            $query['code'] = $request->code;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'GetCategory',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/categories',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetCategoryResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取费用类别
     *  *
     * @param GetCategoryRequest $request GetCategoryRequest
     *
     * @return GetCategoryResponse GetCategoryResponse
     */
    public function getCategory($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetCategoryHeaders([]);

        return $this->getCategoryWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询企业内自定义辅助档案信息
     *  *
     * @param GetDefineRequest $request GetDefineRequest
     * @param GetDefineHeaders $headers GetDefineHeaders
     * @param RuntimeOptions   $runtime runtime options for this request RuntimeOptions
     *
     * @return GetDefineResponse GetDefineResponse
     */
    public function getDefineWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->code)) {
            $body['code'] = $request->code;
        }
        if (!Utils::isUnset($request->name)) {
            $body['name'] = $request->name;
        }
        if (!Utils::isUnset($request->pageNumber)) {
            $body['pageNumber'] = $request->pageNumber;
        }
        if (!Utils::isUnset($request->pageSize)) {
            $body['pageSize'] = $request->pageSize;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'GetDefine',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/customInfos/query',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetDefineResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询企业内自定义辅助档案信息
     *  *
     * @param GetDefineRequest $request GetDefineRequest
     *
     * @return GetDefineResponse GetDefineResponse
     */
    public function getDefine($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetDefineHeaders([]);

        return $this->getDefineWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询企业内自定义辅助档案数据信息
     *  *
     * @param GetDefineDataRequest $request GetDefineDataRequest
     * @param GetDefineDataHeaders $headers GetDefineDataHeaders
     * @param RuntimeOptions       $runtime runtime options for this request RuntimeOptions
     *
     * @return GetDefineDataResponse GetDefineDataResponse
     */
    public function getDefineDataWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->code)) {
            $body['code'] = $request->code;
        }
        if (!Utils::isUnset($request->name)) {
            $body['name'] = $request->name;
        }
        if (!Utils::isUnset($request->pageNumber)) {
            $body['pageNumber'] = $request->pageNumber;
        }
        if (!Utils::isUnset($request->pageSize)) {
            $body['pageSize'] = $request->pageSize;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'GetDefineData',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/customDatas/query',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetDefineDataResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询企业内自定义辅助档案数据信息
     *  *
     * @param GetDefineDataRequest $request GetDefineDataRequest
     *
     * @return GetDefineDataResponse GetDefineDataResponse
     */
    public function getDefineData($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetDefineDataHeaders([]);

        return $this->getDefineDataWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取企业账户
     *  *
     * @param GetFinanceAccountRequest $request GetFinanceAccountRequest
     * @param GetFinanceAccountHeaders $headers GetFinanceAccountHeaders
     * @param RuntimeOptions           $runtime runtime options for this request RuntimeOptions
     *
     * @return GetFinanceAccountResponse GetFinanceAccountResponse
     */
    public function getFinanceAccountWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->accountCode)) {
            $query['accountCode'] = $request->accountCode;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'GetFinanceAccount',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/financeAccounts',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetFinanceAccountResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取企业账户
     *  *
     * @param GetFinanceAccountRequest $request GetFinanceAccountRequest
     *
     * @return GetFinanceAccountResponse GetFinanceAccountResponse
     */
    public function getFinanceAccount($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetFinanceAccountHeaders([]);

        return $this->getFinanceAccountWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取单条项目
     *  *
     * @param GetProjectRequest $request GetProjectRequest
     * @param GetProjectHeaders $headers GetProjectHeaders
     * @param RuntimeOptions    $runtime runtime options for this request RuntimeOptions
     *
     * @return GetProjectResponse GetProjectResponse
     */
    public function getProjectWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->code)) {
            $query['code'] = $request->code;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'GetProject',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/projects',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetProjectResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取单条项目
     *  *
     * @param GetProjectRequest $request GetProjectRequest
     *
     * @return GetProjectResponse GetProjectResponse
     */
    public function getProject($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetProjectHeaders([]);

        return $this->getProjectWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取智能财务单据详情
     *  *
     * @param GetReceiptRequest $request GetReceiptRequest
     * @param GetReceiptHeaders $headers GetReceiptHeaders
     * @param RuntimeOptions    $runtime runtime options for this request RuntimeOptions
     *
     * @return GetReceiptResponse GetReceiptResponse
     */
    public function getReceiptWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->businessId)) {
            $query['businessId'] = $request->businessId;
        }
        if (!Utils::isUnset($request->code)) {
            $query['code'] = $request->code;
        }
        if (!Utils::isUnset($request->modelId)) {
            $query['modelId'] = $request->modelId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'GetReceipt',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/receipts/details',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetReceiptResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取智能财务单据详情
     *  *
     * @param GetReceiptRequest $request GetReceiptRequest
     *
     * @return GetReceiptResponse GetReceiptResponse
     */
    public function getReceipt($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetReceiptHeaders([]);

        return $this->getReceiptWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取智能财务应用内维护的供应商信息
     *  *
     * @param GetSupplierRequest $request GetSupplierRequest
     * @param GetSupplierHeaders $headers GetSupplierHeaders
     * @param RuntimeOptions     $runtime runtime options for this request RuntimeOptions
     *
     * @return GetSupplierResponse GetSupplierResponse
     */
    public function getSupplierWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->code)) {
            $query['code'] = $request->code;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'GetSupplier',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/suppliers/details',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetSupplierResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取智能财务应用内维护的供应商信息
     *  *
     * @param GetSupplierRequest $request GetSupplierRequest
     *
     * @return GetSupplierResponse GetSupplierResponse
     */
    public function getSupplier($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetSupplierHeaders([]);

        return $this->getSupplierWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 订单开票
     *  *
     * @param IssueInvoiceWithOrderRequest $request IssueInvoiceWithOrderRequest
     * @param IssueInvoiceWithOrderHeaders $headers IssueInvoiceWithOrderHeaders
     * @param RuntimeOptions               $runtime runtime options for this request RuntimeOptions
     *
     * @return IssueInvoiceWithOrderResponse IssueInvoiceWithOrderResponse
     */
    public function issueInvoiceWithOrderWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->content)) {
            $body['content'] = $request->content;
        }
        if (!Utils::isUnset($request->financeAppKey)) {
            $body['financeAppKey'] = $request->financeAppKey;
        }
        if (!Utils::isUnset($request->operator)) {
            $body['operator'] = $request->operator;
        }
        if (!Utils::isUnset($request->signature)) {
            $body['signature'] = $request->signature;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'IssueInvoiceWithOrder',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/issueInvoices/order',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return IssueInvoiceWithOrderResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 订单开票
     *  *
     * @param IssueInvoiceWithOrderRequest $request IssueInvoiceWithOrderRequest
     *
     * @return IssueInvoiceWithOrderResponse IssueInvoiceWithOrderResponse
     */
    public function issueInvoiceWithOrder($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new IssueInvoiceWithOrderHeaders([]);

        return $this->issueInvoiceWithOrderWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 根据不同的bizType查询不同的数据
     *  *
     * @param LinkCommonInvokeRequest $request LinkCommonInvokeRequest
     * @param LinkCommonInvokeHeaders $headers LinkCommonInvokeHeaders
     * @param RuntimeOptions          $runtime runtime options for this request RuntimeOptions
     *
     * @return LinkCommonInvokeResponse LinkCommonInvokeResponse
     */
    public function linkCommonInvokeWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->bizType)) {
            $body['bizType'] = $request->bizType;
        }
        if (!Utils::isUnset($request->data)) {
            $body['data'] = $request->data;
        }
        if (!Utils::isUnset($request->invokeId)) {
            $body['invokeId'] = $request->invokeId;
        }
        if (!Utils::isUnset($request->userId)) {
            $body['userId'] = $request->userId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'LinkCommonInvoke',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/link/bizTypes/invoke',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return LinkCommonInvokeResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 根据不同的bizType查询不同的数据
     *  *
     * @param LinkCommonInvokeRequest $request LinkCommonInvokeRequest
     *
     * @return LinkCommonInvokeResponse LinkCommonInvokeResponse
     */
    public function linkCommonInvoke($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new LinkCommonInvokeHeaders([]);

        return $this->linkCommonInvokeWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 订单开票
     *  *
     * @param OrderBillingRequest $request OrderBillingRequest
     * @param OrderBillingHeaders $headers OrderBillingHeaders
     * @param RuntimeOptions      $runtime runtime options for this request RuntimeOptions
     *
     * @return OrderBillingResponse OrderBillingResponse
     */
    public function orderBillingWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->additionInfos)) {
            $body['additionInfos'] = $request->additionInfos;
        }
        if (!Utils::isUnset($request->appKey)) {
            $body['appKey'] = $request->appKey;
        }
        if (!Utils::isUnset($request->applyPerson)) {
            $body['applyPerson'] = $request->applyPerson;
        }
        if (!Utils::isUnset($request->invoiceRemark)) {
            $body['invoiceRemark'] = $request->invoiceRemark;
        }
        if (!Utils::isUnset($request->invoiceType)) {
            $body['invoiceType'] = $request->invoiceType;
        }
        if (!Utils::isUnset($request->isNaturalPerson)) {
            $body['isNaturalPerson'] = $request->isNaturalPerson;
        }
        if (!Utils::isUnset($request->operator)) {
            $body['operator'] = $request->operator;
        }
        if (!Utils::isUnset($request->orderId)) {
            $body['orderId'] = $request->orderId;
        }
        if (!Utils::isUnset($request->payee)) {
            $body['payee'] = $request->payee;
        }
        if (!Utils::isUnset($request->phone)) {
            $body['phone'] = $request->phone;
        }
        if (!Utils::isUnset($request->products)) {
            $body['products'] = $request->products;
        }
        if (!Utils::isUnset($request->purchaserAddress)) {
            $body['purchaserAddress'] = $request->purchaserAddress;
        }
        if (!Utils::isUnset($request->purchaserBankAccount)) {
            $body['purchaserBankAccount'] = $request->purchaserBankAccount;
        }
        if (!Utils::isUnset($request->purchaserBankName)) {
            $body['purchaserBankName'] = $request->purchaserBankName;
        }
        if (!Utils::isUnset($request->purchaserName)) {
            $body['purchaserName'] = $request->purchaserName;
        }
        if (!Utils::isUnset($request->purchaserTaxNo)) {
            $body['purchaserTaxNo'] = $request->purchaserTaxNo;
        }
        if (!Utils::isUnset($request->purchaserTel)) {
            $body['purchaserTel'] = $request->purchaserTel;
        }
        if (!Utils::isUnset($request->remark)) {
            $body['remark'] = $request->remark;
        }
        if (!Utils::isUnset($request->reviewer)) {
            $body['reviewer'] = $request->reviewer;
        }
        if (!Utils::isUnset($request->signature)) {
            $body['signature'] = $request->signature;
        }
        if (!Utils::isUnset($request->taxSign)) {
            $body['taxSign'] = $request->taxSign;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'OrderBilling',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/billings/order',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return OrderBillingResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 订单开票
     *  *
     * @param OrderBillingRequest $request OrderBillingRequest
     *
     * @return OrderBillingResponse OrderBillingResponse
     */
    public function orderBilling($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new OrderBillingHeaders([]);

        return $this->orderBillingWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询企业支付绑定的付款账户列表
     *  *
     * @param PageQueryCorpPayAccountsRequest $request PageQueryCorpPayAccountsRequest
     * @param PageQueryCorpPayAccountsHeaders $headers PageQueryCorpPayAccountsHeaders
     * @param RuntimeOptions                  $runtime runtime options for this request RuntimeOptions
     *
     * @return PageQueryCorpPayAccountsResponse PageQueryCorpPayAccountsResponse
     */
    public function pageQueryCorpPayAccountsWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
        ]);
        $params = new Params([
            'action' => 'PageQueryCorpPayAccounts',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/corpPayAccounts/batch',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return PageQueryCorpPayAccountsResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询企业支付绑定的付款账户列表
     *  *
     * @param PageQueryCorpPayAccountsRequest $request PageQueryCorpPayAccountsRequest
     *
     * @return PageQueryCorpPayAccountsResponse PageQueryCorpPayAccountsResponse
     */
    public function pageQueryCorpPayAccounts($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new PageQueryCorpPayAccountsHeaders([]);

        return $this->pageQueryCorpPayAccountsWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 分页查询账户的银行交易流水
     *  *
     * @param QueryAccountTradeByPageRequest $request QueryAccountTradeByPageRequest
     * @param QueryAccountTradeByPageHeaders $headers QueryAccountTradeByPageHeaders
     * @param RuntimeOptions                 $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryAccountTradeByPageResponse QueryAccountTradeByPageResponse
     */
    public function queryAccountTradeByPageWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->accountId)) {
            $body['accountId'] = $request->accountId;
        }
        if (!Utils::isUnset($request->endDate)) {
            $body['endDate'] = $request->endDate;
        }
        if (!Utils::isUnset($request->filter)) {
            $body['filter'] = $request->filter;
        }
        if (!Utils::isUnset($request->pageNumber)) {
            $body['pageNumber'] = $request->pageNumber;
        }
        if (!Utils::isUnset($request->pageSize)) {
            $body['pageSize'] = $request->pageSize;
        }
        if (!Utils::isUnset($request->startDate)) {
            $body['startDate'] = $request->startDate;
        }
        if (!Utils::isUnset($request->userId)) {
            $body['userId'] = $request->userId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'QueryAccountTradeByPage',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/payments/trades/query',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryAccountTradeByPageResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 分页查询账户的银行交易流水
     *  *
     * @param QueryAccountTradeByPageRequest $request QueryAccountTradeByPageRequest
     *
     * @return QueryAccountTradeByPageResponse QueryAccountTradeByPageResponse
     */
    public function queryAccountTradeByPage($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryAccountTradeByPageHeaders([]);

        return $this->queryAccountTradeByPageWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 根据staffId批量查询返回支付宝userId
     *  *
     * @param QueryAlipayUserIdRequest $request QueryAlipayUserIdRequest
     * @param QueryAlipayUserIdHeaders $headers QueryAlipayUserIdHeaders
     * @param RuntimeOptions           $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryAlipayUserIdResponse QueryAlipayUserIdResponse
     */
    public function queryAlipayUserIdWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->dingUserIds)) {
            $body['dingUserIds'] = $request->dingUserIds;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'QueryAlipayUserId',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/consumption/aliPay/getUserId',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryAlipayUserIdResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 根据staffId批量查询返回支付宝userId
     *  *
     * @param QueryAlipayUserIdRequest $request QueryAlipayUserIdRequest
     *
     * @return QueryAlipayUserIdResponse QueryAlipayUserIdResponse
     */
    public function queryAlipayUserId($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryAlipayUserIdHeaders([]);

        return $this->queryAlipayUserIdWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询审批单上的附件和发票
     *  *
     * @param QueryAttachmentRequest $request QueryAttachmentRequest
     * @param QueryAttachmentHeaders $headers QueryAttachmentHeaders
     * @param RuntimeOptions         $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryAttachmentResponse QueryAttachmentResponse
     */
    public function queryAttachmentWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->attachmentType)) {
            $query['attachmentType'] = $request->attachmentType;
        }
        if (!Utils::isUnset($request->businessId)) {
            $query['businessId'] = $request->businessId;
        }
        if (!Utils::isUnset($request->userId)) {
            $query['userId'] = $request->userId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'QueryAttachment',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/receipts/attachment',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryAttachmentResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询审批单上的附件和发票
     *  *
     * @param QueryAttachmentRequest $request QueryAttachmentRequest
     *
     * @return QueryAttachmentResponse QueryAttachmentResponse
     */
    public function queryAttachment($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryAttachmentHeaders([]);

        return $this->queryAttachmentWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询银行列表
     *  *
     * @param QueryBankRequest $request QueryBankRequest
     * @param QueryBankHeaders $headers QueryBankHeaders
     * @param RuntimeOptions   $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryBankResponse QueryBankResponse
     */
    public function queryBankWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
        ]);
        $params = new Params([
            'action' => 'QueryBank',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/bankinfo/bank',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryBankResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询银行列表
     *  *
     * @param QueryBankRequest $request QueryBankRequest
     *
     * @return QueryBankResponse QueryBankResponse
     */
    public function queryBank($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryBankHeaders([]);

        return $this->queryBankWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询支行名
     *  *
     * @param QueryBranchRequest $request QueryBranchRequest
     * @param QueryBranchHeaders $headers QueryBranchHeaders
     * @param RuntimeOptions     $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryBranchResponse QueryBranchResponse
     */
    public function queryBranchWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->bankName)) {
            $query['bankName'] = $request->bankName;
        }
        if (!Utils::isUnset($request->city)) {
            $query['city'] = $request->city;
        }
        if (!Utils::isUnset($request->province)) {
            $query['province'] = $request->province;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'QueryBranch',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/bankinfo/branch',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryBranchResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询支行名
     *  *
     * @param QueryBranchRequest $request QueryBranchRequest
     *
     * @return QueryBranchResponse QueryBranchResponse
     */
    public function queryBranch($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryBranchHeaders([]);

        return $this->queryBranchWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 批量获取费用类别
     *  *
     * @param QueryCategoryByPageRequest $request QueryCategoryByPageRequest
     * @param QueryCategoryByPageHeaders $headers QueryCategoryByPageHeaders
     * @param RuntimeOptions             $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryCategoryByPageResponse QueryCategoryByPageResponse
     */
    public function queryCategoryByPageWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->pageNumber)) {
            $query['pageNumber'] = $request->pageNumber;
        }
        if (!Utils::isUnset($request->pageSize)) {
            $query['pageSize'] = $request->pageSize;
        }
        if (!Utils::isUnset($request->type)) {
            $query['type'] = $request->type;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'QueryCategoryByPage',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/categories/batch',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryCategoryByPageResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 批量获取费用类别
     *  *
     * @param QueryCategoryByPageRequest $request QueryCategoryByPageRequest
     *
     * @return QueryCategoryByPageResponse QueryCategoryByPageResponse
     */
    public function queryCategoryByPage($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryCategoryByPageHeaders([]);

        return $this->queryCategoryByPageWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询城市列表
     *  *
     * @param QueryCityRequest $request QueryCityRequest
     * @param QueryCityHeaders $headers QueryCityHeaders
     * @param RuntimeOptions   $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryCityResponse QueryCityResponse
     */
    public function queryCityWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->province)) {
            $query['province'] = $request->province;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'QueryCity',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/bankinfo/city',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryCityResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询城市列表
     *  *
     * @param QueryCityRequest $request QueryCityRequest
     *
     * @return QueryCityResponse QueryCityResponse
     */
    public function queryCity($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryCityHeaders([]);

        return $this->queryCityWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 根据回款审批单号查询认领流水
     *  *
     * @param QueryCollectionClaimTradesRequest $request QueryCollectionClaimTradesRequest
     * @param QueryCollectionClaimTradesHeaders $headers QueryCollectionClaimTradesHeaders
     * @param RuntimeOptions                    $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryCollectionClaimTradesResponse QueryCollectionClaimTradesResponse
     */
    public function queryCollectionClaimTradesWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->businessId)) {
            $query['businessId'] = $request->businessId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'QueryCollectionClaimTrades',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/me/collections/claimTrades',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryCollectionClaimTradesResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 根据回款审批单号查询认领流水
     *  *
     * @param QueryCollectionClaimTradesRequest $request QueryCollectionClaimTradesRequest
     *
     * @return QueryCollectionClaimTradesResponse QueryCollectionClaimTradesResponse
     */
    public function queryCollectionClaimTrades($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryCollectionClaimTradesHeaders([]);

        return $this->queryCollectionClaimTradesWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询进件信息
     *  *
     * @param QueryCollectionInfoListRequest $request QueryCollectionInfoListRequest
     * @param QueryCollectionInfoListHeaders $headers QueryCollectionInfoListHeaders
     * @param RuntimeOptions                 $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryCollectionInfoListResponse QueryCollectionInfoListResponse
     */
    public function queryCollectionInfoListWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->status)) {
            $query['status'] = $request->status;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'QueryCollectionInfoList',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/me/collections/accounts',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryCollectionInfoListResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询进件信息
     *  *
     * @param QueryCollectionInfoListRequest $request QueryCollectionInfoListRequest
     *
     * @return QueryCollectionInfoListResponse QueryCollectionInfoListResponse
     */
    public function queryCollectionInfoList($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryCollectionInfoListHeaders([]);

        return $this->queryCollectionInfoListWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询收款订单
     *  *
     * @param QueryCollectionOrderRequest $request QueryCollectionOrderRequest
     * @param QueryCollectionOrderHeaders $headers QueryCollectionOrderHeaders
     * @param RuntimeOptions              $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryCollectionOrderResponse QueryCollectionOrderResponse
     */
    public function queryCollectionOrderWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->instanceId)) {
            $query['instanceId'] = $request->instanceId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'QueryCollectionOrder',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/me/collections/orders',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryCollectionOrderResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询收款订单
     *  *
     * @param QueryCollectionOrderRequest $request QueryCollectionOrderRequest
     *
     * @return QueryCollectionOrderResponse QueryCollectionOrderResponse
     */
    public function queryCollectionOrder($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryCollectionOrderHeaders([]);

        return $this->queryCollectionOrderWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 根据企业名称列表，查询是否在钉钉有组织，及组织的认证状态与规模
     *  *
     * @param QueryCorpScaleRequest $tmpReq  QueryCorpScaleRequest
     * @param QueryCorpScaleHeaders $headers QueryCorpScaleHeaders
     * @param RuntimeOptions        $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryCorpScaleResponse QueryCorpScaleResponse
     */
    public function queryCorpScaleWithOptions($tmpReq, $headers, $runtime)
    {
        Utils::validateModel($tmpReq);
        $request = new QueryCorpScaleShrinkRequest([]);
        OpenApiUtilClient::convert($tmpReq, $request);
        if (!Utils::isUnset($tmpReq->corpNames)) {
            $request->corpNamesShrink = OpenApiUtilClient::arrayToStringWithSpecifiedStyle($tmpReq->corpNames, 'corpNames', 'simple');
        }
        $query = [];
        if (!Utils::isUnset($request->corpNamesShrink)) {
            $query['corpNames'] = $request->corpNamesShrink;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'QueryCorpScale',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/queryCorpScale',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryCorpScaleResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 根据企业名称列表，查询是否在钉钉有组织，及组织的认证状态与规模
     *  *
     * @param QueryCorpScaleRequest $request QueryCorpScaleRequest
     *
     * @return QueryCorpScaleResponse QueryCorpScaleResponse
     */
    public function queryCorpScale($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryCorpScaleHeaders([]);

        return $this->queryCorpScaleWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 分页批量获取智能财务应用内维护的客户信息
     *  *
     * @param QueryCustomerByPageRequest $request QueryCustomerByPageRequest
     * @param QueryCustomerByPageHeaders $headers QueryCustomerByPageHeaders
     * @param RuntimeOptions             $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryCustomerByPageResponse QueryCustomerByPageResponse
     */
    public function queryCustomerByPageWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->pageNumber)) {
            $query['pageNumber'] = $request->pageNumber;
        }
        if (!Utils::isUnset($request->pageSize)) {
            $query['pageSize'] = $request->pageSize;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'QueryCustomerByPage',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/customers/batch',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryCustomerByPageResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 分页批量获取智能财务应用内维护的客户信息
     *  *
     * @param QueryCustomerByPageRequest $request QueryCustomerByPageRequest
     *
     * @return QueryCustomerByPageResponse QueryCustomerByPageResponse
     */
    public function queryCustomerByPage($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryCustomerByPageHeaders([]);

        return $this->queryCustomerByPageWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 批量获取企业账户
     *  *
     * @param QueryEnterpriseAccountByPageRequest $request QueryEnterpriseAccountByPageRequest
     * @param QueryEnterpriseAccountByPageHeaders $headers QueryEnterpriseAccountByPageHeaders
     * @param RuntimeOptions                      $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryEnterpriseAccountByPageResponse QueryEnterpriseAccountByPageResponse
     */
    public function queryEnterpriseAccountByPageWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->pageNumber)) {
            $query['pageNumber'] = $request->pageNumber;
        }
        if (!Utils::isUnset($request->pageSize)) {
            $query['pageSize'] = $request->pageSize;
        }
        if (!Utils::isUnset($request->startStatus)) {
            $query['startStatus'] = $request->startStatus;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'QueryEnterpriseAccountByPage',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/financeAccounts/batch',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryEnterpriseAccountByPageResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 批量获取企业账户
     *  *
     * @param QueryEnterpriseAccountByPageRequest $request QueryEnterpriseAccountByPageRequest
     *
     * @return QueryEnterpriseAccountByPageResponse QueryEnterpriseAccountByPageResponse
     */
    public function queryEnterpriseAccountByPage($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryEnterpriseAccountByPageHeaders([]);

        return $this->queryEnterpriseAccountByPageWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取智能财务企业账户签约地址
     *  *
     * @param QueryEnterpriseAccountSignUrlRequest $request QueryEnterpriseAccountSignUrlRequest
     * @param QueryEnterpriseAccountSignUrlHeaders $headers QueryEnterpriseAccountSignUrlHeaders
     * @param RuntimeOptions                       $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryEnterpriseAccountSignUrlResponse QueryEnterpriseAccountSignUrlResponse
     */
    public function queryEnterpriseAccountSignUrlWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->accountCode)) {
            $query['accountCode'] = $request->accountCode;
        }
        if (!Utils::isUnset($request->userId)) {
            $query['userId'] = $request->userId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'QueryEnterpriseAccountSignUrl',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/enterpriseAccounts/sign',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryEnterpriseAccountSignUrlResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取智能财务企业账户签约地址
     *  *
     * @param QueryEnterpriseAccountSignUrlRequest $request QueryEnterpriseAccountSignUrlRequest
     *
     * @return QueryEnterpriseAccountSignUrlResponse QueryEnterpriseAccountSignUrlResponse
     */
    public function queryEnterpriseAccountSignUrl($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryEnterpriseAccountSignUrlHeaders([]);

        return $this->queryEnterpriseAccountSignUrlWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询组织的企业码开通情况
     *  *
     * @param QueryEnterpriseCodeOpenDetailRequest $request QueryEnterpriseCodeOpenDetailRequest
     * @param QueryEnterpriseCodeOpenDetailHeaders $headers QueryEnterpriseCodeOpenDetailHeaders
     * @param RuntimeOptions                       $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryEnterpriseCodeOpenDetailResponse QueryEnterpriseCodeOpenDetailResponse
     */
    public function queryEnterpriseCodeOpenDetailWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
        ]);
        $params = new Params([
            'action' => 'QueryEnterpriseCodeOpenDetail',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/enterprisecode/getOpenDetail',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryEnterpriseCodeOpenDetailResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询组织的企业码开通情况
     *  *
     * @param QueryEnterpriseCodeOpenDetailRequest $request QueryEnterpriseCodeOpenDetailRequest
     *
     * @return QueryEnterpriseCodeOpenDetailResponse QueryEnterpriseCodeOpenDetailResponse
     */
    public function queryEnterpriseCodeOpenDetail($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryEnterpriseCodeOpenDetailHeaders([]);

        return $this->queryEnterpriseCodeOpenDetailWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询支付订单详情
     *  *
     * @param string                                 $instanceId
     * @param QueryInstancePaymentOrderDetailRequest $request    QueryInstancePaymentOrderDetailRequest
     * @param QueryInstancePaymentOrderDetailHeaders $headers    QueryInstancePaymentOrderDetailHeaders
     * @param RuntimeOptions                         $runtime    runtime options for this request RuntimeOptions
     *
     * @return QueryInstancePaymentOrderDetailResponse QueryInstancePaymentOrderDetailResponse
     */
    public function queryInstancePaymentOrderDetailWithOptions($instanceId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->orderNo)) {
            $query['orderNo'] = $request->orderNo;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'QueryInstancePaymentOrderDetail',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/instances/' . $instanceId . '/paymentOrders/details',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryInstancePaymentOrderDetailResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询支付订单详情
     *  *
     * @param string                                 $instanceId
     * @param QueryInstancePaymentOrderDetailRequest $request    QueryInstancePaymentOrderDetailRequest
     *
     * @return QueryInstancePaymentOrderDetailResponse QueryInstancePaymentOrderDetailResponse
     */
    public function queryInstancePaymentOrderDetail($instanceId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryInstancePaymentOrderDetailHeaders([]);

        return $this->queryInstancePaymentOrderDetailWithOptions($instanceId, $request, $headers, $runtime);
    }

    /**
     * @summary 发票数据迁移，根据数据key查询具体数据data
     *  *
     * @param QueryInvoiceTransferDataRequest $tmpReq  QueryInvoiceTransferDataRequest
     * @param QueryInvoiceTransferDataHeaders $headers QueryInvoiceTransferDataHeaders
     * @param RuntimeOptions                  $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryInvoiceTransferDataResponse QueryInvoiceTransferDataResponse
     */
    public function queryInvoiceTransferDataWithOptions($tmpReq, $headers, $runtime)
    {
        Utils::validateModel($tmpReq);
        $request = new QueryInvoiceTransferDataShrinkRequest([]);
        OpenApiUtilClient::convert($tmpReq, $request);
        if (!Utils::isUnset($tmpReq->body)) {
            $request->bodyShrink = OpenApiUtilClient::arrayToStringWithSpecifiedStyle($tmpReq->body, 'body', 'json');
        }
        $query = [];
        if (!Utils::isUnset($request->bodyShrink)) {
            $query['body'] = $request->bodyShrink;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'QueryInvoiceTransferData',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/invoices/transferredDatas/query',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryInvoiceTransferDataResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 发票数据迁移，根据数据key查询具体数据data
     *  *
     * @param QueryInvoiceTransferDataRequest $request QueryInvoiceTransferDataRequest
     *
     * @return QueryInvoiceTransferDataResponse QueryInvoiceTransferDataResponse
     */
    public function queryInvoiceTransferData($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryInvoiceTransferDataHeaders([]);

        return $this->queryInvoiceTransferDataWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询支付的权益使用信息
     *  *
     * @param QueryPaymentBenefitRequest $request QueryPaymentBenefitRequest
     * @param QueryPaymentBenefitHeaders $headers QueryPaymentBenefitHeaders
     * @param RuntimeOptions             $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryPaymentBenefitResponse QueryPaymentBenefitResponse
     */
    public function queryPaymentBenefitWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->userId)) {
            $query['userId'] = $request->userId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'QueryPaymentBenefit',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/payments/benefits',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryPaymentBenefitResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询支付的权益使用信息
     *  *
     * @param QueryPaymentBenefitRequest $request QueryPaymentBenefitRequest
     *
     * @return QueryPaymentBenefitResponse QueryPaymentBenefitResponse
     */
    public function queryPaymentBenefit($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryPaymentBenefitHeaders([]);

        return $this->queryPaymentBenefitWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 支付笔数/主体权益查询
     *  *
     * @param QueryPaymentBenefitClientIdRequest $request QueryPaymentBenefitClientIdRequest
     * @param QueryPaymentBenefitClientIdHeaders $headers QueryPaymentBenefitClientIdHeaders
     * @param RuntimeOptions                     $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryPaymentBenefitClientIdResponse QueryPaymentBenefitClientIdResponse
     */
    public function queryPaymentBenefitClientIdWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->clientId)) {
            $query['clientId'] = $request->clientId;
        }
        if (!Utils::isUnset($request->corpId)) {
            $query['corpId'] = $request->corpId;
        }
        if (!Utils::isUnset($request->userId)) {
            $query['userId'] = $request->userId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'QueryPaymentBenefitClientId',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/query/benefit',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryPaymentBenefitClientIdResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 支付笔数/主体权益查询
     *  *
     * @param QueryPaymentBenefitClientIdRequest $request QueryPaymentBenefitClientIdRequest
     *
     * @return QueryPaymentBenefitClientIdResponse QueryPaymentBenefitClientIdResponse
     */
    public function queryPaymentBenefitClientId($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryPaymentBenefitClientIdHeaders([]);

        return $this->queryPaymentBenefitClientIdWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询智能财务支付订单信息
     *  *
     * @param QueryPaymentOrderDetailRequest $tmpReq  QueryPaymentOrderDetailRequest
     * @param QueryPaymentOrderDetailHeaders $headers QueryPaymentOrderDetailHeaders
     * @param RuntimeOptions                 $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryPaymentOrderDetailResponse QueryPaymentOrderDetailResponse
     */
    public function queryPaymentOrderDetailWithOptions($tmpReq, $headers, $runtime)
    {
        Utils::validateModel($tmpReq);
        $request = new QueryPaymentOrderDetailShrinkRequest([]);
        OpenApiUtilClient::convert($tmpReq, $request);
        if (!Utils::isUnset($tmpReq->outBizNoList)) {
            $request->outBizNoListShrink = OpenApiUtilClient::arrayToStringWithSpecifiedStyle($tmpReq->outBizNoList, 'outBizNoList', 'json');
        }
        $query = [];
        if (!Utils::isUnset($request->outBizNoListShrink)) {
            $query['outBizNoList'] = $request->outBizNoListShrink;
        }
        if (!Utils::isUnset($request->userId)) {
            $query['userId'] = $request->userId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'QueryPaymentOrderDetail',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/payments/orders',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryPaymentOrderDetailResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询智能财务支付订单信息
     *  *
     * @param QueryPaymentOrderDetailRequest $request QueryPaymentOrderDetailRequest
     *
     * @return QueryPaymentOrderDetailResponse QueryPaymentOrderDetailResponse
     */
    public function queryPaymentOrderDetail($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryPaymentOrderDetailHeaders([]);

        return $this->queryPaymentOrderDetailWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询支付回单信息
     *  *
     * @param string                        $instanceId
     * @param QueryPaymentRecallFileRequest $request    QueryPaymentRecallFileRequest
     * @param QueryPaymentRecallFileHeaders $headers    QueryPaymentRecallFileHeaders
     * @param RuntimeOptions                $runtime    runtime options for this request RuntimeOptions
     *
     * @return QueryPaymentRecallFileResponse QueryPaymentRecallFileResponse
     */
    public function queryPaymentRecallFileWithOptions($instanceId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->userId)) {
            $query['userId'] = $request->userId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'QueryPaymentRecallFile',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/payments/recallFiles/' . $instanceId . '',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryPaymentRecallFileResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询支付回单信息
     *  *
     * @param string                        $instanceId
     * @param QueryPaymentRecallFileRequest $request    QueryPaymentRecallFileRequest
     *
     * @return QueryPaymentRecallFileResponse QueryPaymentRecallFileResponse
     */
    public function queryPaymentRecallFile($instanceId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryPaymentRecallFileHeaders([]);

        return $this->queryPaymentRecallFileWithOptions($instanceId, $request, $headers, $runtime);
    }

    /**
     * @summary 查询支付回单信息，权限集与QueryPaymentRecallFile不同
     *  *
     * @param string                            $instanceId
     * @param QueryPaymentRecallFileVTwoRequest $request    QueryPaymentRecallFileVTwoRequest
     * @param QueryPaymentRecallFileVTwoHeaders $headers    QueryPaymentRecallFileVTwoHeaders
     * @param RuntimeOptions                    $runtime    runtime options for this request RuntimeOptions
     *
     * @return QueryPaymentRecallFileVTwoResponse QueryPaymentRecallFileVTwoResponse
     */
    public function queryPaymentRecallFileVTwoWithOptions($instanceId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->userId)) {
            $query['userId'] = $request->userId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'QueryPaymentRecallFileVTwo',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/payments/recallFilesV2/' . $instanceId . '',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryPaymentRecallFileVTwoResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询支付回单信息，权限集与QueryPaymentRecallFile不同
     *  *
     * @param string                            $instanceId
     * @param QueryPaymentRecallFileVTwoRequest $request    QueryPaymentRecallFileVTwoRequest
     *
     * @return QueryPaymentRecallFileVTwoResponse QueryPaymentRecallFileVTwoResponse
     */
    public function queryPaymentRecallFileVTwo($instanceId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryPaymentRecallFileVTwoHeaders([]);

        return $this->queryPaymentRecallFileVTwoWithOptions($instanceId, $request, $headers, $runtime);
    }

    /**
     * @summary 查询支付订单的状态
     *  *
     * @param QueryPaymentStatusRequest $request QueryPaymentStatusRequest
     * @param QueryPaymentStatusHeaders $headers QueryPaymentStatusHeaders
     * @param RuntimeOptions            $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryPaymentStatusResponse QueryPaymentStatusResponse
     */
    public function queryPaymentStatusWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->instanceId)) {
            $query['instanceId'] = $request->instanceId;
        }
        if (!Utils::isUnset($request->orderNo)) {
            $query['orderNo'] = $request->orderNo;
        }
        if (!Utils::isUnset($request->userId)) {
            $query['userId'] = $request->userId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'QueryPaymentStatus',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/payments/statuses',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryPaymentStatusResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询支付订单的状态
     *  *
     * @param QueryPaymentStatusRequest $request QueryPaymentStatusRequest
     *
     * @return QueryPaymentStatusResponse QueryPaymentStatusResponse
     */
    public function queryPaymentStatus($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryPaymentStatusHeaders([]);

        return $this->queryPaymentStatusWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询对应权限点的人员staffId
     *  *
     * @param QueryPermissionUserIdsRequest $request QueryPermissionUserIdsRequest
     * @param QueryPermissionUserIdsHeaders $headers QueryPermissionUserIdsHeaders
     * @param RuntimeOptions                $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryPermissionUserIdsResponse QueryPermissionUserIdsResponse
     */
    public function queryPermissionUserIdsWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
        ]);
        $params = new Params([
            'action' => 'QueryPermissionUserIds',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/consumption/permission/getUserIds',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryPermissionUserIdsResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询对应权限点的人员staffId
     *  *
     * @param QueryPermissionUserIdsRequest $request QueryPermissionUserIdsRequest
     *
     * @return QueryPermissionUserIdsResponse QueryPermissionUserIdsResponse
     */
    public function queryPermissionUserIds($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryPermissionUserIdsHeaders([]);

        return $this->queryPermissionUserIdsWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 批量获取商品信息
     *  *
     * @param QueryProductByPageRequest $request QueryProductByPageRequest
     * @param QueryProductByPageHeaders $headers QueryProductByPageHeaders
     * @param RuntimeOptions            $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryProductByPageResponse QueryProductByPageResponse
     */
    public function queryProductByPageWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->pageNumber)) {
            $query['pageNumber'] = $request->pageNumber;
        }
        if (!Utils::isUnset($request->pageSize)) {
            $query['pageSize'] = $request->pageSize;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'QueryProductByPage',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/products/query',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryProductByPageResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 批量获取商品信息
     *  *
     * @param QueryProductByPageRequest $request QueryProductByPageRequest
     *
     * @return QueryProductByPageResponse QueryProductByPageResponse
     */
    public function queryProductByPage($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryProductByPageHeaders([]);

        return $this->queryProductByPageWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 批量获取项目信息
     *  *
     * @param QueryProjectByPageRequest $request QueryProjectByPageRequest
     * @param QueryProjectByPageHeaders $headers QueryProjectByPageHeaders
     * @param RuntimeOptions            $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryProjectByPageResponse QueryProjectByPageResponse
     */
    public function queryProjectByPageWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->pageNumber)) {
            $query['pageNumber'] = $request->pageNumber;
        }
        if (!Utils::isUnset($request->pageSize)) {
            $query['pageSize'] = $request->pageSize;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'QueryProjectByPage',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/projects/batch',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryProjectByPageResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 批量获取项目信息
     *  *
     * @param QueryProjectByPageRequest $request QueryProjectByPageRequest
     *
     * @return QueryProjectByPageResponse QueryProjectByPageResponse
     */
    public function queryProjectByPage($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryProjectByPageHeaders([]);

        return $this->queryProjectByPageWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询省份列表
     *  *
     * @param QueryProvinceRequest $request QueryProvinceRequest
     * @param QueryProvinceHeaders $headers QueryProvinceHeaders
     * @param RuntimeOptions       $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryProvinceResponse QueryProvinceResponse
     */
    public function queryProvinceWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
        ]);
        $params = new Params([
            'action' => 'QueryProvince',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/bankinfo/province',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryProvinceResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询省份列表
     *  *
     * @param QueryProvinceRequest $request QueryProvinceRequest
     *
     * @return QueryProvinceResponse QueryProvinceResponse
     */
    public function queryProvince($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryProvinceHeaders([]);

        return $this->queryProvinceWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 批量查询智能财务单据主数据信息
     *  *
     * @param QueryReceiptForInvoiceRequest $request QueryReceiptForInvoiceRequest
     * @param QueryReceiptForInvoiceHeaders $headers QueryReceiptForInvoiceHeaders
     * @param RuntimeOptions                $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryReceiptForInvoiceResponse QueryReceiptForInvoiceResponse
     */
    public function queryReceiptForInvoiceWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->accountantBookId)) {
            $body['accountantBookId'] = $request->accountantBookId;
        }
        if (!Utils::isUnset($request->applyStatusList)) {
            $body['applyStatusList'] = $request->applyStatusList;
        }
        if (!Utils::isUnset($request->bizStatusList)) {
            $body['bizStatusList'] = $request->bizStatusList;
        }
        if (!Utils::isUnset($request->companyCode)) {
            $body['companyCode'] = $request->companyCode;
        }
        if (!Utils::isUnset($request->endTime)) {
            $body['endTime'] = $request->endTime;
        }
        if (!Utils::isUnset($request->pageNumber)) {
            $body['pageNumber'] = $request->pageNumber;
        }
        if (!Utils::isUnset($request->pageSize)) {
            $body['pageSize'] = $request->pageSize;
        }
        if (!Utils::isUnset($request->receiptStatusList)) {
            $body['receiptStatusList'] = $request->receiptStatusList;
        }
        if (!Utils::isUnset($request->searchParams)) {
            $body['searchParams'] = $request->searchParams;
        }
        if (!Utils::isUnset($request->startTime)) {
            $body['startTime'] = $request->startTime;
        }
        if (!Utils::isUnset($request->title)) {
            $body['title'] = $request->title;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'QueryReceiptForInvoice',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/invoices/receipts/query',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryReceiptForInvoiceResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 批量查询智能财务单据主数据信息
     *  *
     * @param QueryReceiptForInvoiceRequest $request QueryReceiptForInvoiceRequest
     *
     * @return QueryReceiptForInvoiceResponse QueryReceiptForInvoiceResponse
     */
    public function queryReceiptForInvoice($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryReceiptForInvoiceHeaders([]);

        return $this->queryReceiptForInvoiceWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 分页获取智能财务单据详情列表
     *  *
     * @param QueryReceiptsByPageRequest $tmpReq  QueryReceiptsByPageRequest
     * @param QueryReceiptsByPageHeaders $headers QueryReceiptsByPageHeaders
     * @param RuntimeOptions             $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryReceiptsByPageResponse QueryReceiptsByPageResponse
     */
    public function queryReceiptsByPageWithOptions($tmpReq, $headers, $runtime)
    {
        Utils::validateModel($tmpReq);
        $request = new QueryReceiptsByPageShrinkRequest([]);
        OpenApiUtilClient::convert($tmpReq, $request);
        if (!Utils::isUnset($tmpReq->modelIds)) {
            $request->modelIdsShrink = OpenApiUtilClient::arrayToStringWithSpecifiedStyle($tmpReq->modelIds, 'modelIds', 'json');
        }
        $query = [];
        if (!Utils::isUnset($request->endTime)) {
            $query['endTime'] = $request->endTime;
        }
        if (!Utils::isUnset($request->modelIdsShrink)) {
            $query['modelIds'] = $request->modelIdsShrink;
        }
        if (!Utils::isUnset($request->pageIndex)) {
            $query['pageIndex'] = $request->pageIndex;
        }
        if (!Utils::isUnset($request->pageSize)) {
            $query['pageSize'] = $request->pageSize;
        }
        if (!Utils::isUnset($request->startTime)) {
            $query['startTime'] = $request->startTime;
        }
        if (!Utils::isUnset($request->timeFilterField)) {
            $query['timeFilterField'] = $request->timeFilterField;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'QueryReceiptsByPage',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/receipts',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryReceiptsByPageResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 分页获取智能财务单据详情列表
     *  *
     * @param QueryReceiptsByPageRequest $request QueryReceiptsByPageRequest
     *
     * @return QueryReceiptsByPageResponse QueryReceiptsByPageResponse
     */
    public function queryReceiptsByPage($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryReceiptsByPageHeaders([]);

        return $this->queryReceiptsByPageWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 分页批量获取智能财务应用内维护的供应商信息
     *  *
     * @param QuerySupplierByPageRequest $request QuerySupplierByPageRequest
     * @param QuerySupplierByPageHeaders $headers QuerySupplierByPageHeaders
     * @param RuntimeOptions             $runtime runtime options for this request RuntimeOptions
     *
     * @return QuerySupplierByPageResponse QuerySupplierByPageResponse
     */
    public function querySupplierByPageWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->pageNumber)) {
            $query['pageNumber'] = $request->pageNumber;
        }
        if (!Utils::isUnset($request->pageSize)) {
            $query['pageSize'] = $request->pageSize;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'QuerySupplierByPage',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/suppliers',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QuerySupplierByPageResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 分页批量获取智能财务应用内维护的供应商信息
     *  *
     * @param QuerySupplierByPageRequest $request QuerySupplierByPageRequest
     *
     * @return QuerySupplierByPageResponse QuerySupplierByPageResponse
     */
    public function querySupplierByPage($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QuerySupplierByPageHeaders([]);

        return $this->querySupplierByPageWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询组织是否命中走新发票应用
     *  *
     * @param QueryUseNewInvoiceAppRequest $request QueryUseNewInvoiceAppRequest
     * @param QueryUseNewInvoiceAppHeaders $headers QueryUseNewInvoiceAppHeaders
     * @param RuntimeOptions               $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryUseNewInvoiceAppResponse QueryUseNewInvoiceAppResponse
     */
    public function queryUseNewInvoiceAppWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
        ]);
        $params = new Params([
            'action' => 'QueryUseNewInvoiceApp',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/invoice/appGray',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryUseNewInvoiceAppResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询组织是否命中走新发票应用
     *  *
     * @param QueryUseNewInvoiceAppRequest $request QueryUseNewInvoiceAppRequest
     *
     * @return QueryUseNewInvoiceAppResponse QueryUseNewInvoiceAppResponse
     */
    public function queryUseNewInvoiceApp($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryUseNewInvoiceAppHeaders([]);

        return $this->queryUseNewInvoiceAppWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询用户角色成员，支持分页，可获取某个企业主体下的角色成员
     *  *
     * @param QueryUserRoleListRequest $request QueryUserRoleListRequest
     * @param QueryUserRoleListHeaders $headers QueryUserRoleListHeaders
     * @param RuntimeOptions           $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryUserRoleListResponse QueryUserRoleListResponse
     */
    public function queryUserRoleListWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->companyCode)) {
            $query['companyCode'] = $request->companyCode;
        }
        if (!Utils::isUnset($request->userId)) {
            $query['userId'] = $request->userId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'QueryUserRoleList',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/users/roles',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryUserRoleListResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询用户角色成员，支持分页，可获取某个企业主体下的角色成员
     *  *
     * @param QueryUserRoleListRequest $request QueryUserRoleListRequest
     *
     * @return QueryUserRoleListResponse QueryUserRoleListResponse
     */
    public function queryUserRoleList($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryUserRoleListHeaders([]);

        return $this->queryUserRoleListWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 签约企业账户
     *  *
     * @param SignEnterpriseAccountRequest $request SignEnterpriseAccountRequest
     * @param SignEnterpriseAccountHeaders $headers SignEnterpriseAccountHeaders
     * @param RuntimeOptions               $runtime runtime options for this request RuntimeOptions
     *
     * @return SignEnterpriseAccountResponse SignEnterpriseAccountResponse
     */
    public function signEnterpriseAccountWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->accountCode)) {
            $query['accountCode'] = $request->accountCode;
        }
        if (!Utils::isUnset($request->bankCardNo)) {
            $query['bankCardNo'] = $request->bankCardNo;
        }
        if (!Utils::isUnset($request->bankOpenId)) {
            $query['bankOpenId'] = $request->bankOpenId;
        }
        if (!Utils::isUnset($request->channelType)) {
            $query['channelType'] = $request->channelType;
        }
        if (!Utils::isUnset($request->feeItemCode)) {
            $query['feeItemCode'] = $request->feeItemCode;
        }
        if (!Utils::isUnset($request->issueNo)) {
            $query['issueNo'] = $request->issueNo;
        }
        if (!Utils::isUnset($request->operator)) {
            $query['operator'] = $request->operator;
        }
        if (!Utils::isUnset($request->signOperateType)) {
            $query['signOperateType'] = $request->signOperateType;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'SignEnterpriseAccount',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/enterpriseAccounts/sign',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return SignEnterpriseAccountResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 签约企业账户
     *  *
     * @param SignEnterpriseAccountRequest $request SignEnterpriseAccountRequest
     *
     * @return SignEnterpriseAccountResponse SignEnterpriseAccountResponse
     */
    public function signEnterpriseAccount($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new SignEnterpriseAccountHeaders([]);

        return $this->signEnterpriseAccountWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 发送银企支付回单文件信息
     *  *
     * @param SyncReceiptRecallRequest $request SyncReceiptRecallRequest
     * @param SyncReceiptRecallHeaders $headers SyncReceiptRecallHeaders
     * @param RuntimeOptions           $runtime runtime options for this request RuntimeOptions
     *
     * @return SyncReceiptRecallResponse SyncReceiptRecallResponse
     */
    public function syncReceiptRecallWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->fileDownloadUrl)) {
            $query['fileDownloadUrl'] = $request->fileDownloadUrl;
        }
        if (!Utils::isUnset($request->fileName)) {
            $query['fileName'] = $request->fileName;
        }
        if (!Utils::isUnset($request->orderNo)) {
            $query['orderNo'] = $request->orderNo;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'SyncReceiptRecall',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/receipts/syncRecall',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return SyncReceiptRecallResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 发送银企支付回单文件信息
     *  *
     * @param SyncReceiptRecallRequest $request SyncReceiptRecallRequest
     *
     * @return SyncReceiptRecallResponse SyncReceiptRecallResponse
     */
    public function syncReceiptRecall($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new SyncReceiptRecallHeaders([]);

        return $this->syncReceiptRecallWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 更新智能财务档案的状态
     *  *
     * @param UpdateAuxiliaryStatusRequest $request UpdateAuxiliaryStatusRequest
     * @param UpdateAuxiliaryStatusHeaders $headers UpdateAuxiliaryStatusHeaders
     * @param RuntimeOptions               $runtime runtime options for this request RuntimeOptions
     *
     * @return UpdateAuxiliaryStatusResponse UpdateAuxiliaryStatusResponse
     */
    public function updateAuxiliaryStatusWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->auxiliaryId)) {
            $query['auxiliaryId'] = $request->auxiliaryId;
        }
        if (!Utils::isUnset($request->auxiliaryType)) {
            $query['auxiliaryType'] = $request->auxiliaryType;
        }
        if (!Utils::isUnset($request->operateType)) {
            $query['operateType'] = $request->operateType;
        }
        if (!Utils::isUnset($request->userId)) {
            $query['userId'] = $request->userId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'UpdateAuxiliaryStatus',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/auxiliaries/status',
            'method' => 'PUT',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return UpdateAuxiliaryStatusResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 更新智能财务档案的状态
     *  *
     * @param UpdateAuxiliaryStatusRequest $request UpdateAuxiliaryStatusRequest
     *
     * @return UpdateAuxiliaryStatusResponse UpdateAuxiliaryStatusResponse
     */
    public function updateAuxiliaryStatus($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new UpdateAuxiliaryStatusHeaders([]);

        return $this->updateAuxiliaryStatusWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 更新币种税率
     *  *
     * @param UpdateCurrencyRateRequest $request UpdateCurrencyRateRequest
     * @param UpdateCurrencyRateHeaders $headers UpdateCurrencyRateHeaders
     * @param RuntimeOptions            $runtime runtime options for this request RuntimeOptions
     *
     * @return UpdateCurrencyRateResponse UpdateCurrencyRateResponse
     */
    public function updateCurrencyRateWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->code)) {
            $query['code'] = $request->code;
        }
        if (!Utils::isUnset($request->rate)) {
            $query['rate'] = $request->rate;
        }
        if (!Utils::isUnset($request->type)) {
            $query['type'] = $request->type;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'UpdateCurrencyRate',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/currency/updateRate',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return UpdateCurrencyRateResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 更新币种税率
     *  *
     * @param UpdateCurrencyRateRequest $request UpdateCurrencyRateRequest
     *
     * @return UpdateCurrencyRateResponse UpdateCurrencyRateResponse
     */
    public function updateCurrencyRate($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new UpdateCurrencyRateHeaders([]);

        return $this->updateCurrencyRateWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 更新智能财务的企业账户
     *  *
     * @param UpdateFinanceEnterpriseAccountRequest $request UpdateFinanceEnterpriseAccountRequest
     * @param UpdateFinanceEnterpriseAccountHeaders $headers UpdateFinanceEnterpriseAccountHeaders
     * @param RuntimeOptions                        $runtime runtime options for this request RuntimeOptions
     *
     * @return UpdateFinanceEnterpriseAccountResponse UpdateFinanceEnterpriseAccountResponse
     */
    public function updateFinanceEnterpriseAccountWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->accountCode)) {
            $body['accountCode'] = $request->accountCode;
        }
        if (!Utils::isUnset($request->accountName)) {
            $body['accountName'] = $request->accountName;
        }
        if (!Utils::isUnset($request->accountType)) {
            $body['accountType'] = $request->accountType;
        }
        if (!Utils::isUnset($request->bankCardNo)) {
            $body['bankCardNo'] = $request->bankCardNo;
        }
        if (!Utils::isUnset($request->bankCode)) {
            $body['bankCode'] = $request->bankCode;
        }
        if (!Utils::isUnset($request->bankName)) {
            $body['bankName'] = $request->bankName;
        }
        if (!Utils::isUnset($request->city)) {
            $body['city'] = $request->city;
        }
        if (!Utils::isUnset($request->description)) {
            $body['description'] = $request->description;
        }
        if (!Utils::isUnset($request->officialName)) {
            $body['officialName'] = $request->officialName;
        }
        if (!Utils::isUnset($request->officialNumber)) {
            $body['officialNumber'] = $request->officialNumber;
        }
        if (!Utils::isUnset($request->province)) {
            $body['province'] = $request->province;
        }
        if (!Utils::isUnset($request->taxNature)) {
            $body['taxNature'] = $request->taxNature;
        }
        if (!Utils::isUnset($request->taxNo)) {
            $body['taxNo'] = $request->taxNo;
        }
        if (!Utils::isUnset($request->userId)) {
            $body['userId'] = $request->userId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'UpdateFinanceEnterpriseAccount',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/enterpriseAccounts',
            'method' => 'PUT',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return UpdateFinanceEnterpriseAccountResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 更新智能财务的企业账户
     *  *
     * @param UpdateFinanceEnterpriseAccountRequest $request UpdateFinanceEnterpriseAccountRequest
     *
     * @return UpdateFinanceEnterpriseAccountResponse UpdateFinanceEnterpriseAccountResponse
     */
    public function updateFinanceEnterpriseAccount($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new UpdateFinanceEnterpriseAccountHeaders([]);

        return $this->updateFinanceEnterpriseAccountWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 更新单据的支付状态
     *  *
     * @param string                         $instanceId
     * @param UpdateInstanceOrderInfoRequest $tmpReq     UpdateInstanceOrderInfoRequest
     * @param UpdateInstanceOrderInfoHeaders $headers    UpdateInstanceOrderInfoHeaders
     * @param RuntimeOptions                 $runtime    runtime options for this request RuntimeOptions
     *
     * @return UpdateInstanceOrderInfoResponse UpdateInstanceOrderInfoResponse
     */
    public function updateInstanceOrderInfoWithOptions($instanceId, $tmpReq, $headers, $runtime)
    {
        Utils::validateModel($tmpReq);
        $request = new UpdateInstanceOrderInfoShrinkRequest([]);
        OpenApiUtilClient::convert($tmpReq, $request);
        if (!Utils::isUnset($tmpReq->payerBank)) {
            $request->payerBankShrink = OpenApiUtilClient::arrayToStringWithSpecifiedStyle($tmpReq->payerBank, 'payerBank', 'json');
        }
        $query = [];
        if (!Utils::isUnset($request->failReason)) {
            $query['failReason'] = $request->failReason;
        }
        if (!Utils::isUnset($request->orderNo)) {
            $query['orderNo'] = $request->orderNo;
        }
        if (!Utils::isUnset($request->outOrderNo)) {
            $query['outOrderNo'] = $request->outOrderNo;
        }
        if (!Utils::isUnset($request->payerBankShrink)) {
            $query['payerBank'] = $request->payerBankShrink;
        }
        if (!Utils::isUnset($request->paymentTime)) {
            $query['paymentTime'] = $request->paymentTime;
        }
        if (!Utils::isUnset($request->status)) {
            $query['status'] = $request->status;
        }
        if (!Utils::isUnset($request->userId)) {
            $query['userId'] = $request->userId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'UpdateInstanceOrderInfo',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/instances/' . $instanceId . '/paymentOrders/states',
            'method' => 'PUT',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return UpdateInstanceOrderInfoResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 更新单据的支付状态
     *  *
     * @param string                         $instanceId
     * @param UpdateInstanceOrderInfoRequest $request    UpdateInstanceOrderInfoRequest
     *
     * @return UpdateInstanceOrderInfoResponse UpdateInstanceOrderInfoResponse
     */
    public function updateInstanceOrderInfo($instanceId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new UpdateInstanceOrderInfoHeaders([]);

        return $this->updateInstanceOrderInfoWithOptions($instanceId, $request, $headers, $runtime);
    }

    /**
     * @summary 发票数据迁移，新发票应用上报已成功搬移数据
     *  *
     * @param UpdateInvoiceDataTransferDoneRequest $request UpdateInvoiceDataTransferDoneRequest
     * @param UpdateInvoiceDataTransferDoneHeaders $headers UpdateInvoiceDataTransferDoneHeaders
     * @param RuntimeOptions                       $runtime runtime options for this request RuntimeOptions
     *
     * @return UpdateInvoiceDataTransferDoneResponse UpdateInvoiceDataTransferDoneResponse
     */
    public function updateInvoiceDataTransferDoneWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
        ]);
        $params = new Params([
            'action' => 'UpdateInvoiceDataTransferDone',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/invoices/transferredDatas/statuses',
            'method' => 'PUT',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return UpdateInvoiceDataTransferDoneResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 发票数据迁移，新发票应用上报已成功搬移数据
     *  *
     * @param UpdateInvoiceDataTransferDoneRequest $request UpdateInvoiceDataTransferDoneRequest
     *
     * @return UpdateInvoiceDataTransferDoneResponse UpdateInvoiceDataTransferDoneResponse
     */
    public function updateInvoiceDataTransferDone($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new UpdateInvoiceDataTransferDoneHeaders([]);

        return $this->updateInvoiceDataTransferDoneWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 用于更新智能财务企业票池内对应发票的下载链接
     *  *
     * @param UpdateInvoiceUrlRequest $tmpReq  UpdateInvoiceUrlRequest
     * @param UpdateInvoiceUrlHeaders $headers UpdateInvoiceUrlHeaders
     * @param RuntimeOptions          $runtime runtime options for this request RuntimeOptions
     *
     * @return UpdateInvoiceUrlResponse UpdateInvoiceUrlResponse
     */
    public function updateInvoiceUrlWithOptions($tmpReq, $headers, $runtime)
    {
        Utils::validateModel($tmpReq);
        $request = new UpdateInvoiceUrlShrinkRequest([]);
        OpenApiUtilClient::convert($tmpReq, $request);
        if (!Utils::isUnset($tmpReq->body)) {
            $request->bodyShrink = OpenApiUtilClient::arrayToStringWithSpecifiedStyle($tmpReq->body, 'body', 'json');
        }
        $query = [];
        if (!Utils::isUnset($request->bodyShrink)) {
            $query['body'] = $request->bodyShrink;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'UpdateInvoiceUrl',
            'version' => 'bizfinance_2.0',
            'protocol' => 'HTTP',
            'pathname' => '/v2.0/bizfinance/invoices/urls',
            'method' => 'PUT',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return UpdateInvoiceUrlResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 用于更新智能财务企业票池内对应发票的下载链接
     *  *
     * @param UpdateInvoiceUrlRequest $request UpdateInvoiceUrlRequest
     *
     * @return UpdateInvoiceUrlResponse UpdateInvoiceUrlResponse
     */
    public function updateInvoiceUrl($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new UpdateInvoiceUrlHeaders([]);

        return $this->updateInvoiceUrlWithOptions($request, $headers, $runtime);
    }
}
